"""Local-only LeadOps demonstration. Not a production service."""
import json
import sqlite3
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

ROOT = Path(__file__).resolve().parent
DATABASE = ROOT / "leads.sqlite3"

def connect():
    db = sqlite3.connect(DATABASE)
    db.row_factory = sqlite3.Row
    return db

with connect() as db:
    db.execute("CREATE TABLE IF NOT EXISTS leads (id INTEGER PRIMARY KEY, name TEXT NOT NULL, company TEXT NOT NULL, status TEXT NOT NULL DEFAULT 'New')")

class Handler(BaseHTTPRequestHandler):
    def respond(self, status, content, content_type):
        self.send_response(status)
        self.send_header("Content-Type", content_type)
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(content)

    def json_response(self, status, value):
        self.respond(status, json.dumps(value).encode(), "application/json; charset=utf-8")

    def do_GET(self):
        if self.path == "/":
            self.respond(200, (ROOT / "index.html").read_bytes(), "text/html; charset=utf-8")
        elif self.path == "/api/leads":
            with connect() as db:
                rows = db.execute("SELECT id, name, company, status FROM leads ORDER BY id DESC").fetchall()
            self.json_response(200, [dict(row) for row in rows])
        else:
            self.send_error(404)

    def do_POST(self):
        if self.path != "/api/leads":
            self.send_error(404)
            return
        try:
            length = int(self.headers.get("Content-Length", "0"))
            if length < 1 or length > 4096:
                raise ValueError()
            data = json.loads(self.rfile.read(length))
            name = data.get("name", "").strip()
            company = data.get("company", "").strip()
            if not name or not company or len(name) > 100 or len(company) > 100:
                raise ValueError()
        except (ValueError, TypeError, AttributeError):
            self.json_response(400, {"error": "Enter a name and company, each up to 100 characters."})
            return
        with connect() as db:
            cursor = db.execute("INSERT INTO leads (name, company) VALUES (?, ?)", (name, company))
            lead_id = cursor.lastrowid
        self.json_response(201, {"id": lead_id, "name": name, "company": company, "status": "New"})

if __name__ == "__main__":
    print("LeadOps demo: http://127.0.0.1:8000", flush=True)
    ThreadingHTTPServer(("127.0.0.1", 8000), Handler).serve_forever()
