import json, threading, urllib.request, urllib.error
from http.server import HTTPServer
import pytest
from jobfeed.feed import search

J = [
    {"company": "A", "title": "Data Analyst", "city": "pune", "experience": "Fresher", "posted_on": "2026-11-01"},
    {"company": "B", "title": "Business Analyst", "city": "Pune", "experience": "Internship", "posted_on": "2026-11-20"},
    {"company": "C", "title": "Data Analyst", "city": "bangalore", "experience": "Fresher", "posted_on": "2026-11-10"},
    {"company": "D", "title": "Senior Analyst", "city": "Pune", "experience": "5+ years", "posted_on": "2026-11-30"},
]

def ids(jobs): return [j["company"] for j in jobs]

def test_no_filters_returns_freshers_newest_first():
    assert ids(search(J)) == ["B", "C", "A"]

def test_city_is_case_and_alias_insensitive():
    assert ids(search(J, city="PUNE")) == ["B", "A"]
    assert ids(search(J, city="bangalore")) == ["C"]
    assert ids(search(J, city="Bengaluru")) == ["C"]

def test_role_substring_case_insensitive():
    assert ids(search(J, role_contains="  DATA ")) == ["C", "A"]

def test_combined_filters_and_fresher_off():
    assert ids(search(J, city="Pune", role_contains="analyst", fresher_only=False)) == ["D", "B", "A"]

def test_no_match_returns_empty_list():
    assert search(J, city="Atlantis") == []
    assert search(J, role_contains="astronaut") == []
    assert search([]) == []

def test_does_not_mutate_input():
    search(J, city="pune")
    assert J[0]["city"] == "pune"

def test_missing_field_raises():
    with pytest.raises(KeyError):
        search([{"title": "x"}])

@pytest.fixture(scope="module")
def base():
    from api.jobs import handler
    srv = HTTPServer(("127.0.0.1", 0), handler)
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    yield f"http://127.0.0.1:{srv.server_port}"
    srv.shutdown()

def get(url):
    with urllib.request.urlopen(url) as r:
        return r.status, r.headers["Content-Type"], json.load(r)

def test_endpoint_filters_and_sorts(base):
    status, ctype, body = get(base + "/jobs?city=Pune&q=analyst")
    assert status == 200 and ctype == "application/json"
    assert body and all(j["city"] == "Pune" and "analyst" in j["title"].lower() for j in body)
    assert [j["posted_on"] for j in body] == sorted((j["posted_on"] for j in body), reverse=True)

def test_endpoint_no_params_and_no_match(base):
    assert len(get(base + "/jobs")[2]) > 0
    assert get(base + "/jobs?city=Atlantis")[2] == []

def test_endpoint_unknown_path_404(base):
    with pytest.raises(urllib.error.HTTPError) as e:
        urllib.request.urlopen(base + "/nope")
    assert e.value.code == 404

def test_endpoint_rejects_post(base):
    with pytest.raises(urllib.error.HTTPError) as e:
        urllib.request.urlopen(urllib.request.Request(base + "/jobs", data=b"x", method="POST"))
    assert e.value.code == 501
