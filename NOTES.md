# Notes (did both tracks: backend + frontend)
Page: https://fresher-jobs.rdibbayajyoti.workers.dev
API: https://fresher-jobs.rdibbayajyoti.workers.dev/jobs?city=Pune&q=analyst
Broke: city aliases were case-sensitive. Fix: look up `c.lower()`.
Broke: "0-2 yrs" was read as 2. Fix: take the smallest number.
Broke: duplicates differing in case were kept. Fix: lowercase the key.
Added: `search()` (newest first) and `GET /jobs` (`api/jobs.py`, stdlib).
Added: tests in `tests/test_search.py`; existing tests unedited.
Frontend: `public/index.html`, served with the API by `worker.py`.
Threw away: auth, paging, caching (not needed for 325 posts).
