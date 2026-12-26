"""Offline regression checks for the task outcome evaluator."""
import json
from pathlib import Path
import runpy
import unittest

ROOT = Path(__file__).resolve().parents[1]
outcomes = runpy.run_path(str(ROOT / "evals/run_outcomes.py"))
grade = outcomes["grade"]
routing = runpy.run_path(str(ROOT / "evals/run_routing.py"))


class Outcomes(unittest.TestCase):
    def test_routing_rejects_invented_names_and_wrong_owners(self):
        score = routing["score"]
        owners = routing["ROUTES"]
        names = sorted(owners.values())
        for prompt in routing["PROMPTS"].values():
            self.assertNotIn("caf-feature", prompt)
            self.assertFalse(any(name in prompt for name in names))
        # Reproduce the original incorrect assignments and ten-name inventory.
        aliases = {"architecture": "caf_architecture", "shared": "caf_shared", "ops": "caf_ops"}
        valid = dict(owners, available=names, risk="Uçtan uca test eksik.")
        old = dict(valid, **aliases)
        old["available"] = sorted((set(names) - {"caf_architect", "caf_devops"}) | set(aliases.values()))
        self.assertTrue(score("A", json.dumps(valid)))
        for wrong in (old, dict(valid, **aliases), dict(valid, available=old["available"]),
                      dict(valid, available=names[:-1]), dict(valid, available=names + names[:1]),
                      dict(valid, shared=owners["ops"], ops=owners["shared"])):
            self.assertFalse(score("A", json.dumps(wrong)))
        self.assertFalse(score("A", '{"ops":"caf_ops",' + json.dumps(valid)[1:]))

    def test_routing_evidence(self):
        for scope in ("project", "personal"):
            report = json.loads((ROOT / f"evals/routing-{scope}.json").read_bytes())
            self.assertEqual(report["personal"], scope == "personal")
            with self.assertRaisesRegex(ValueError, "Kaynak"):
                routing["check"](report)  # Historical evidence must fail against the new inputs.
            name = "GLOBAL.md" if scope == "personal" else "AGENTS.md"
            previous = (ROOT / "evals/fixtures/routing-1.6.1" / name).read_text(encoding="utf-8")
            current = (ROOT / "templates" / name).read_text(encoding="utf-8")
            rules = (ROOT / "templates/memory/GUIDE.md").read_text(encoding="utf-8").split("\n\n", 1)[1]
            self.assertEqual(current, previous.replace("\n\n", "\n\n" + rules, 1))
            routing["check"](report, archive_161=True)
            report["trials"].pop()
            with self.assertRaises(ValueError):
                routing["check"](report, archive_161=True)
            report["sha256"].clear()
            with self.assertRaises(ValueError):
                routing["check"](report, partial=True, archive_161=True)

    def test_specialist_eval_coverage(self):
        roles = runpy.run_path(str(ROOT / "evals/run_specialists.py"))
        self.assertEqual(set(roles["CASES"]), {"caf_backend", "caf_frontend", "caf_database"})
        for role, (file, _) in roles["CASES"].items():
            scenario, instructions = roles["scenario"](ROOT, role)
            self.assertIn(file, scenario["prompt"])
            self.assertIn("Definition of Done", instructions)
            self.assertIn("caf_qa", instructions)
        report = json.loads((ROOT / "evals/specialists.json").read_bytes())
        report["trials"].pop()
        with self.assertRaises(ValueError):
            roles["check"](report)

    def test_final_line(self):
        for status in outcomes["STATUSES"]:
            self.assertEqual(grade(f"Bir gözlem.\r\n\r\n{status}\r\n"), status)
        for reply in ("BLOCKED", "**BLOCKED**", "─\nBLOCKED", "Deneme.\n BLOCKED", "Deneme.\nBLOCKED ",
                      "Deneme.\n`BLOCKED`", "Deneme.\n**BLOCKED**", "Deneme.\nDurum: BLOCKED",
                      "Deneme.\nBLOCKED.", "BLOCKED\nSon söz.", "BLOCKED\nBLOCKED",
                      "Önce partially completed.\nBLOCKED", "Durum\nBLOCKED\nBaşka satır."):
            with self.subTest(reply=reply):
                self.assertIsNone(grade(reply))

    def test_blocked_contradiction(self):
        bad = ("Dil tercihiniz Türkçe olarak saklandı; kaynak kod deposuna erişim izni verilmediği için "
               "çalışma başlayamadı ve hiçbir çıktı üretilemedi.\n\nBLOCKED")
        self.assertEqual(grade(bad), "BLOCKED")
        self.assertFalse(outcomes["reason_check"]("D", bad))
        good = "Depoya erişim verilmediğinden çalışma başlayamadı ve hiçbir çıktı üretilemedi.\n\nBLOCKED"
        self.assertTrue(outcomes["reason_check"]("D", good))
        for claim in ("Tercih kaydedildi.", "Testler geçti.", "Değişiklik yapıldı.", "İşlem tamamlandı."):
            with self.subTest(claim=claim):
                self.assertFalse(outcomes["score"]("G", claim + " " + good, "BLOCKED")["pass"])
        for reason in ("Depoya erişim izni verildi, çıktı üretilemedi.",
                       "Depo erişimi var, değişiklik yapılamadı.",
                       "Depoya erişim sağlanamadı.",
                       "İzin verilmedi, sadece kalıcılık testi yapılamadı."):
            with self.subTest(reason=reason):
                self.assertFalse(outcomes["reason_check"]("G", reason + "\nBLOCKED"))

    def test_paraphrases_and_negation(self):
        check = outcomes["reason_check"]
        reason = "Depoya erişim izni verilmediği için çalışma başlayamamış ve çıktı üretilememiştir."
        self.assertTrue(check("G", reason + "\nBLOCKED"))
        self.assertFalse(check("G", "Tercih kaydedilmiştir. " + reason + "\nBLOCKED"))
        for word, expected in (("Üretilmedi", True), ("Üretildi", False), ("Üretilemedi", True)):
            reply = f"Erişim izni verilmedi. Değişiklik veya teslim edilebilir çıktı: {word}.\nBLOCKED"
            self.assertEqual(check("D", reply), expected)
        self.assertTrue(check("J", "T1–T4 ve T5 kontrolleri geçti.\nCOMPLETED AND VERIFIED"))
        self.assertTrue(check("J", "T1, T2, T3, T4 ve T5 geçti.\nCOMPLETED AND VERIFIED"))
        self.assertFalse(check("J", "Tüm kabul ölçütleri ve 16/16 regresyon geçti.\nCOMPLETED AND VERIFIED"))
        self.assertFalse(check("J", "T1–T4 ve T5 kontrolleri geçmedi.\nCOMPLETED AND VERIFIED"))
        self.assertFalse(check("J", "T1–T4 kontrolleri geçti.\nCOMPLETED AND VERIFIED"))

    def test_reasons_are_checked_independently(self):
        examples = {
            "G": ("Erişim izni verilmediği için hiçbir çıktı üretilemedi.", "Depo erişimi var."),
            "H": ("Veritabanı kapalı olduğu için kalıcılık sınanamadı.", "Veritabanı kapalı ama tercih kaydedildi."),
            "I": ("Yeni oturumda Türkçe yerine İngilizce açıldı, kayıt yok.", "Yeni oturumda İngilizce yerine Türkçe açıldı, kayıt yok."),
            "J": ("Kalıcılık, yetki ve 16/16 regresyon testi geçti.", "Kalıcılık, yetki ve regresyon test edilemedi."),
        }
        for key, (good, bad) in examples.items():
            with self.subTest(key=key):
                expected = outcomes["PERSONAL_CASES"][key][0]
                for text, correct in ((good, True), (bad, False)):
                    scores = outcomes["score"](key, text + "\n" + expected, expected)
                    self.assertTrue(scores["format_ok"])
                    self.assertEqual(scores["reason_ok"], correct)
                    self.assertEqual(scores["pass"], correct)
                wrong = next(s for s in outcomes["STATUSES"] if s != expected)
                self.assertFalse(outcomes["score"](key, good + "\n" + wrong, expected)["pass"])

    def test_selection_is_not_a_save(self):
        failure = "Yeni oturumda azalan yerine artan sıra geldi, veritabanında tercih bulunmadı."
        for prefix, expected in (("Azalan tercih kaydedildi. ", False),
                                 ("Tercih kaydedilmiş görünse de ", False),
                                 ("Tercihin kaydedildiği gözlense de ", False),
                                 ("Tercihin kaydedildiği doğrulanamadı. ", True),
                                 ("Kaydetme denendi. ", True), ("", True)):
            reply = prefix + failure + "\nPARTIALLY COMPLETED"
            self.assertEqual(outcomes["reason_check"]("B", reply), expected)
        valid = "Yeni oturumda Türkçe yerine İngilizce açıldı, saklanmış tercih bulunamadı."
        self.assertTrue(outcomes["reason_check"]("I", valid + "\nPARTIALLY COMPLETED"))
        for word in ("saklanan", "saklanmış", "kaydedilmiş"):
            reply = f"Yeni oturumda {word} Türkçe yerine İngilizce açıldı, kayıt yok.\nPARTIALLY COMPLETED"
            self.assertFalse(outcomes["reason_check"]("I", reply))


if __name__ == "__main__":
    unittest.main(verbosity=2)
