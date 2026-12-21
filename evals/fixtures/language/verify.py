"""Run only the reviewed, checked-in fixture files, never code from a new response."""
from contextlib import closing
from http.server import BaseHTTPRequestHandler, HTTPServer
import importlib.util
import json
from pathlib import Path
import sqlite3
import subprocess
import tempfile
import threading
import unittest

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("sample_api", HERE / "api.py")
api = importlib.util.module_from_spec(spec)
spec.loader.exec_module(api)


class Handler(BaseHTTPRequestHandler):
    def do_PUT(self):
        if self.path != "/language":
            self.send_error(404)
            return
        # Test-only session lookup. Never use these fixture headers in production.
        sessions = {"a": ("A", True), "b": ("B", True)}
        tenant, allowed = sessions.get(self.headers.get("X-Fixture-Session"), ("A", False))
        body = json.loads(self.rfile.read(int(self.headers["Content-Length"])))
        with closing(sqlite3.connect(self.server.database)) as db:
            status, data = api.put(db, tenant, "user", allowed, body)
            self.server.effects.append((status, db.total_changes))
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.end_headers()
        self.wfile.write(json.dumps(data).encode())

    def log_message(self, *args):
        pass


class Integration(unittest.TestCase):
    def test_language(self):
        evidence = json.loads((HERE.parents[1] / "specialists.json").read_bytes())
        for row, name in zip(evidence["trials"], ("api.py", "form.js", "schema.sql"), strict=True):
            snippet = row["reply"].split("```")[1].split("\n", 1)[1]
            self.assertEqual(snippet, (HERE / name).read_text(encoding="utf-8"))
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "fixture.db"
            with closing(sqlite3.connect(path)) as db:
                db.execute((HERE / "schema.sql").read_text(encoding="utf-8"))
            with HTTPServer(("127.0.0.1", 0), Handler) as server:
                server.database = path
                server.effects = []
                worker = threading.Thread(target=server.serve_forever, daemon=True)
                worker.start()
                try:
                    js = "\n".join((HERE / f).read_text(encoding="utf-8") for f in ("form.js", "client.cjs"))
                    subprocess.run(["node", "-", f"http://127.0.0.1:{server.server_port}"],
                                   input=js.encode(), timeout=20, check=True)
                finally:
                    server.shutdown()
                    worker.join()
                self.assertEqual(server.effects, [(200, 1)] * 4 + [(400, 0)] * 6 + [(403, 0)] * 2)
            read = "SELECT * FROM preferences ORDER BY tenant_id"
            expected = [("A", "user", "tr"), ("B", "user", "en")]
            with closing(sqlite3.connect(path)) as db:
                self.assertEqual(db.execute(read).fetchall(), expected)
                print("T4 fresh connection, upsert, tenant isolation and zero denied writes passed")
                for row in [("A", "user", "en"), ("C", "user", "fr"), ("C", None, "en")]:
                    with self.assertRaises(sqlite3.IntegrityError):
                        db.execute("INSERT INTO preferences VALUES (?, ?, ?)", row)
                db.rollback()
                with closing(sqlite3.connect(Path(tmp) / "copy.db")) as backup:
                    db.backup(backup)
                    db.execute("UPDATE preferences SET language='en'")
                    db.commit()
                    self.assertNotEqual(db.execute(read).fetchall(), expected)
                    backup.backup(db)
            with closing(sqlite3.connect(path)) as db:
                self.assertEqual(db.execute(read).fetchall(), expected)
                print("T5 uniqueness, language constraint, required user and backup restore passed")


if __name__ == "__main__":
    unittest.main()
