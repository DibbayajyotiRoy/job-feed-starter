"""Cloudflare Python Worker: GET /jobs?city=Pune&q=analyst -> JSON. public/ is served as static assets."""
import json, os
from urllib.parse import urlparse, parse_qs
from workers import WorkerEntrypoint, Response
from jobfeed.feed import load, search

JOBS = load(os.path.join(os.path.dirname(__file__), "data", "jobs.json"))

class Default(WorkerEntrypoint):
    async def fetch(self, request):
        url = urlparse(request.url)
        if url.path.rstrip("/") != "/jobs":
            return Response("not found", status=404)
        q = parse_qs(url.query)
        body = search(JOBS, city=q.get("city", [None])[0], role_contains=q.get("q", [None])[0])
        return Response(json.dumps(body), headers={"content-type": "application/json"})
