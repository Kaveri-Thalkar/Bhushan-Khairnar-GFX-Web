# Run: python backend/app.py   (set ADMIN_KEY to see orders at /admin)
import json, os, re, sqlite3, time, uuid, hmac
from datetime import datetime, timezone
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

BASE = Path(__file__).resolve().parent
ROOT = BASE.parent
FRONT = ROOT / "frontend"
DB = Path(os.environ.get("DB_DIR", ROOT / "database")) / "orders.db"
PORT = int(os.environ.get("PORT", 3000))
HOST = os.environ.get("HOST", "127.0.0.1")
ADMIN_KEY = os.environ.get("ADMIN_KEY", "")
# Keep these names and prices the same as in frontend/index.html
PRICES = {"6 wedding card designs": 65, "5 Kojagiri designs": 55,
          "Banner design (mobile)": 299, "YouTube thumbnail design": 399, "Photoshop basics": 499}
hits = {}

def query(sql, args=()):
    con = sqlite3.connect(DB)
    con.row_factory = sqlite3.Row
    try:
        with con:
            return [dict(r) for r in con.execute(sql, args)]
    finally:
        con.close()

query((ROOT / "database" / "schema.sql").read_text(encoding="utf-8"))

class Handler(BaseHTTPRequestHandler):
    timeout = 10

    def send(self, code, body, kind="application/json"):
        data = body if isinstance(body, bytes) else json.dumps(body).encode()
        self.send_response(code)
        self.send_header("Content-Type", kind + "; charset=utf-8")
        self.send_header("Content-Length", str(len(data)))
        self.send_header("X-Content-Type-Options", "nosniff")
        self.end_headers()
        self.wfile.write(data)

    def do_GET(self):
        path = self.path.split("?")[0]
        pages = {"/": "index.html", "/admin": "admin.html"}
        if path in pages:
            return self.send(200, (FRONT / pages[path]).read_bytes(), "text/html")
        if path == "/api/orders":
            key = self.headers.get("x-admin-key", "")
            if not ADMIN_KEY or not hmac.compare_digest(key.encode(), ADMIN_KEY.encode()):
                return self.send(401, {"error": "Wrong admin key"})
            return self.send(200, query("SELECT * FROM orders ORDER BY date DESC"))
        self.send(404, {"error": "Not found"})

    def do_POST(self):
        if self.path != "/api/orders":
            return self.send(404, {"error": "Not found"})
        ip, now = self.client_address[0], time.time()
        recent = [t for t in hits.get(ip, []) if now - t < 60] + [now]
        hits[ip] = recent
        if len(recent) > 10:
            return self.send(429, {"error": "Too many requests. Try again in a minute."})
        try:
            size = int(self.headers.get("Content-Length", 0))
            if not 0 < size <= 2000:
                raise ValueError
            d = json.loads(self.rfile.read(size))
            item, name, phone = d.get("item"), str(d.get("name", "")).strip(), str(d.get("phone", ""))
            if item not in PRICES:
                return self.send(400, {"error": "Unknown item"})
            if not name:
                return self.send(400, {"error": "Enter your name"})
            if not re.fullmatch(r"[6-9][0-9]{9}", phone):
                return self.send(400, {"error": "Enter a 10 digit mobile number"})
            order = {"id": uuid.uuid4().hex[:8], "item": item, "price": PRICES[item], "name": name[:60],
                     "phone": phone, "status": "payment not verified",
                     "date": datetime.now(timezone.utc).isoformat()}
            query("INSERT INTO orders VALUES (:id,:item,:price,:name,:phone,:status,:date)", order)
            self.send(201, {"id": order["id"]})
        except (ValueError, TypeError, AttributeError):
            self.send(400, {"error": "Could not save the order"})

if __name__ == "__main__":
    print(f"Running on http://localhost:{PORT}")
    ThreadingHTTPServer((HOST, PORT), Handler).serve_forever()
