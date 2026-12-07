# Fresher Jobs

A small job feed for freshers: 325 fictional posts cleaned down to 164 roles needing 0–1 years.
Built for a hiring task, covering both the backend and frontend tracks.

| | Link |
|---|---|
| **Frontend (live page)** | https://fresher-jobs.rdibbayajyoti.workers.dev |
| **Backend (live API)** | https://fresher-jobs.rdibbayajyoti.workers.dev/jobs?city=Pune&q=analyst |

## Features
- **Page:** mobile-first, city filter with landmark icons, search suggestions, light and dark themes.
- **API:** `GET /jobs?city=&q=` returns fresher posts as JSON, newest first. Both parameters are optional.
- **Cleaning:** city aliases (Bangalore → Bengaluru), duplicate removal, experience parsing.

## Run it
```bash
python -m venv .venv && source .venv/bin/activate
pip install pytest && pytest -q   # 14 tests
python api/jobs.py                # API at http://localhost:8000/jobs
npx wrangler deploy               # page + API to Cloudflare (needs your own login)
```

## Layout
| Path | What it is |
|---|---|
| `jobfeed/feed.py` | cleaning and `search()` |
| `api/jobs.py` | local HTTP server (standard library) |
| `worker.py` | the same API on Cloudflare Workers |
| `public/index.html` | the page (Tailwind, no build step) |
| `tests/` | pytest suite |

## Known limits
- "Senior" titles appear if their experience field says 0–1 years.
- Tailwind compiles in the browser, so the first load is slower.
- All results render at once (no paging).

See [NOTES.md](NOTES.md) for what broke and what changed, and [PROMPTS.md](PROMPTS.md) for the AI prompts used.
