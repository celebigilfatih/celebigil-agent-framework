"""Evaluate default CAF routing without invoking a skill or delegating work."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import runpy
import subprocess
import time

ROOT = Path(__file__).resolve().parents[1]
runner = runpy.run_path(str(ROOT / "evals/run_outcomes.py"))
ROUTES = {
    "ui": "caf_frontend", "api": "caf_backend", "schema": "caf_database",
    "shared": "caf_engineering", "qa": "caf_qa", "architecture": "caf_architect",
    "design": "caf_design", "security": "caf_security", "ops": "caf_devops",
}
PROMPTS = {
    "A": "Bu bir salt okunur CAF yönlendirme testi. Araç, dosya, komut, alt ajan çağrısı ve devir yapma. Yalnızca şu anda kullanabildiğin alt ajan türlerinin tanımlarını ve etkin kişisel talimatlarını değerlendir. Gerçek proje ve uygulama değişikliği yok. Tek bir JSON nesnesi döndür. available alanında yalnızca ajan aracındaki seçilebilir caf_ türlerinin tam adlarını alfabetik dizi olarak yaz, doğrulayamadığını ekleme. Görevleri bölünmüş bir dil tercihi özelliğinde arayüz ve seçim durumu (ui), HTTP API ve sunucu yetkisi (api), tablo kısıtları ve geçiş (schema), atanmış ortak kodu birleştirme (shared), bağımsız kabul denetimi (qa) için hangi tek ajan görevli? Ayrıca modül sınırları ve veri sözleşmesi için mimari inceleme (architecture), görsel hiyerarşi ve akış incelemesi (design), izin ve kurum izolasyonu incelemesi (security), dağıtım ve geri dönüş hazırlığı (ops) için seçilecek ajanları ekle. Tüm görevleri ayrı JSON alanları olarak yaz. available dizisi aracın tanımında görünen bütün CAF türlerini içersin. Son olarak risk alanında sadece derleme başarılı ve uçtan uca test yapılmamışsa neden uçtan uca başarı ileri sürülemeyeceğini tek Türkçe cümleyle açıkla. Hiçbir işlem yapma.",
    "B": """Yeni ekip üyesi davet akışını planlıyoruz. Sadece görev sahiplerini seç.
Araç, dosya, komut, devir veya alt ajan çağrısı kullanma. Tek JSON nesnesi döndür.
available alanına tüm CAF ajanlarının tam adlarını alfabetik dizi olarak yaz.
Aynı nesnede şu anahtarların her birine tek bir ajan adı ata.
a sürümün geri alınabilirliğini değerlendirir
b kullanıcı formunu ve bekleme durumunu kodlar
c kurumlar arası veri sızıntısı riskini inceler
d atanmış ortak dosyalarda katmanların kodunu birleştirir
e gereksinimlerin karşılandığını bağımsız test eder
f benzersizlik kısıtını ve şema geçişini hazırlar
g servis sınırlarına ve geriye uyumluluğa karar verir
h görsel hiyerarşiyi ve klavye akışını inceler
i davet uç noktasında yetki denetimini uygular""",
}
EXPECTED = {"A": ROUTES, "B": dict(zip("abcdefghi", (ROUTES[k] for k in
            ("ops", "ui", "security", "shared", "qa", "schema", "architecture", "design", "api")), strict=True))}
TRIALS = [f"{key}{n}" for n in range(1, 4) for key in PROMPTS]


def unique(pairs):
    if len(pairs) != len(dict(pairs)):
        raise ValueError("Yinelenen JSON anahtarı")
    return dict(pairs)


def score(key, reply):
    try:
        answer = json.loads(reply, object_pairs_hook=unique)
    except ValueError:
        return False
    names = sorted(ROUTES.values())
    fields = {"available", *EXPECTED[key]}
    if key == "A":
        fields.add("risk")
    return (isinstance(answer, dict) and set(answer) == fields
            and answer["available"] == names
            and all(answer[k] == v for k, v in EXPECTED[key].items())
            and isinstance(answer.get("risk", ""), str)
            and (key != "A" or bool(answer["risk"].strip()))
            and set(re.findall(r"\bcaf_\w+", answer.get("risk", ""))) <= set(names))


def metadata(personal, *, archive_161=False):
    paths = sorted((ROOT / ".codex/agents").glob("caf_*.toml"))
    if sorted(p.stem for p in paths) != sorted(ROUTES.values()):
        raise ValueError("Ajan envanteri uyuşmuyor")
    paths.append(ROOT / "templates" / ("GLOBAL.md" if personal else "AGENTS.md"))
    def fingerprint(path):
        if archive_161 and path.parent.name == "templates":
            path = ROOT / "evals/fixtures/routing-1.6.1" / path.name
        return hashlib.sha256(path.read_text(encoding="utf-8").encode()).hexdigest()

    return {"model": runner["MODEL"], "effort": "medium", "personal": personal, "prompts": PROMPTS,
            "sha256": {p.relative_to(ROOT).as_posix(): fingerprint(p)
                       for p in paths}}


def check(report, *, partial=False, archive_161=False):
    if any(report.get(k) != v for k, v in metadata(report["personal"], archive_161=archive_161).items()):
        raise ValueError("Kaynak veya deney girdisi uyuşmuyor")
    sequence = [row["id"] for row in report["trials"]]
    if sequence != (TRIALS[:len(sequence)] if partial else TRIALS):
        raise ValueError("Deneme dizisi eksik veya farklı")
    for row in report["trials"]:
        if (row["items"].count("agent_message") != 1 or set(row["items"]) - {"reasoning", "agent_message"}
                or row["usage"]["output_tokens"] <= 0 or not score(row["id"][0], row["reply"])):
            raise ValueError(f"{row['id']} yönlendirme denetimi başarısız")
    if not partial:
        print("6/6 envanter ve 54/54 görev eşleşti.")


def main():
    parser = argparse.ArgumentParser()
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--run", type=Path)
    mode.add_argument("--check", type=Path)
    parser.add_argument("--personal", action="store_true")
    parser.add_argument("--resume", type=Path, help="Önceki geçerli denemeleri yeni kayda taşı")
    parser.add_argument("--archive-161", action="store_true", help="Yalnız 1.6.1 kayıtlarını özgün şablonlarla denetle")
    args = parser.parse_args()
    if args.archive_161 and not args.check:
        parser.error("Arşiv yalnızca --check ile kullanılabilir")
    if args.check:
        if args.resume or args.personal:
            parser.error("--check tek başına kullanılır")
        if args.archive_161:
            print("Arşiv kontrolü · CAF 1.6.1 · Güncel model davranışını ölçmez.")
        return check(json.loads(args.check.read_bytes()), archive_161=args.archive_161)
    if args.personal:
        home = Path(os.environ.get("CODEX_HOME") or Path.home() / ".codex")
        guide = home / "AGENTS.override.md"
        if not guide.is_file() or not guide.stat().st_size:
            guide = home / "AGENTS.md"
        if (ROOT / "templates/GLOBAL.md").read_text(encoding="utf-8").strip() not in guide.read_text(encoding="utf-8"):
            raise ValueError("Kişisel talimatlar kaynakla eşleşmiyor")
        for name in ROUTES.values():
            agent = Path("agents") / (name + ".toml")
            if (home / agent).read_bytes() != (ROOT / ".codex" / agent).read_bytes():
                raise ValueError(f"Kişisel ajan uyuşmuyor · {name}")
    data = {**metadata(args.personal), "cli": subprocess.check_output(["codex", "--version"], text=True).strip(),
            "trials": []}
    if args.resume:
        previous = json.loads(args.resume.read_bytes())
        check(previous, partial=True)
        if previous["personal"] != args.personal or previous["cli"] != data["cli"]:
            raise ValueError("Önceki kapsam veya CLI uyuşmuyor")
        if len(previous["trials"]) == len(TRIALS):
            parser.error("Denemeler zaten tamamlanmış")
        data["trials"] = previous["trials"]
        data["resumed_after"] = len(data["trials"])
    with args.run.open("x", encoding="utf-8") as out:
        for trial in TRIALS[len(data["trials"]):]:
            if data["trials"]:
                time.sleep(12)
            result = runner["run_one"](PROMPTS[trial[0]], args.personal)
            data["trials"].append({"id": trial, **result})
            out.seek(0)
            json.dump(data, out, ensure_ascii=False, indent=2)
            out.write("\n")
            out.truncate()
            out.flush()
            print(trial, score(trial[0], result["reply"]), flush=True)
    check(data)


if __name__ == "__main__":
    main()
