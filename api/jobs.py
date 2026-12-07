"""GET /jobs?city=Pune&q=analyst -> JSON. Local: python api/jobs.py. Vercel: picks up `handler`."""
import json, os, sys
from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import urlparse, parse_qs

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
from jobfeed.feed import load, search

JOBS = load(os.path.join(ROOT, "data", "jobs.json"))

class handler(BaseHTTPRequestHandler):
    def do_GET(self):
        url = urlparse(self.path)
        if url.path.rstrip("/") not in ("/jobs", "/api/jobs"):
            return self._send(404, {"error": "not found"})
        q = parse_qs(url.query)
        self._send(200, search(JOBS, city=q.get("city", [None])[0], role_contains=q.get("q", [None])[0]))

    def _send(self, status, body):
        data = json.dumps(body).encode()
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

if __name__ == "__main__":
    HTTPServer(("", int(os.environ.get("PORT", 8000))), handler).serve_forever()
