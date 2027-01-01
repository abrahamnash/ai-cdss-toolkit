"""Checks that the library tables stay clean: no repeats, no blanks where a reader needs a fact."""
import csv
from pathlib import Path

LIB = Path(__file__).resolve().parents[1] / "library"


def rows(name):
    with open(LIB / name, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def test_works_have_the_facts_a_reader_needs():
    for r in rows("works.csv"):
        for field in ("name", "link", "result", "could_be_wrong", "why", "numbers_checked", "found_in"):
            assert r[field].strip(), (r["name"], field)
        assert r["verdict"] in {"use", "try", "watch", "avoid"}
        assert r["read_level"] in {"title", "summary", "full"}


def test_no_work_is_listed_twice():
    links = [r["link"].lower().rstrip("/") for r in rows("works.csv")]
    assert len(links) == len(set(links))


def test_people_have_a_source_and_no_email():
    for r in rows("people.csv"):
        assert r["person"] and r["source"], r
        assert "@gmail" not in str(r) and "mailto:" not in str(r)


def test_coverage_is_honest():
    assert {r["how_well_searched"] for r in rows("coverage.csv")} <= {"well", "lightly", "not searched"}


# --- The twenty searches of job D ---
import sys
sys.path.insert(0, str(LIB / "scripts"))
import check_inbox, check_pages


def new_rows():
    return [r for f in ("systems.csv", "papers.csv", "code.csv") for r in rows(f) if r["found_by"][:2].isdigit()]


def test_every_new_row_says_what_it_does_how_it_was_tested_and_how_it_could_be_wrong():
    for r in new_rows():
        for field in ("name", "link", "what_it_does", "how_we_would_use_it", "evidence", "how_it_could_be_wrong", "licence"):
            assert r[field].strip(), (r["name"], field)
        assert r["status"] in check_inbox.STATUS and r["read_level"].split(" (")[0] in check_inbox.READ, r["name"]


def test_new_rows_are_listed_once_and_hold_nothing_private():
    import re
    links = [r["link"].lower().rstrip("/") for r in new_rows()]
    assert len(links) == len(set(links))
    for p in list(LIB.rglob("*.csv")) + list(LIB.rglob("*.md")) + list(LIB.rglob("*.py")):
        t = p.read_text(encoding="utf-8")
        assert not re.search(r"/home/claude|/root/|@(gmail|hotmail|outlook|yahoo)\.", t) or p.name == "test_library.py", p
        assert not re.search(r"https?://[^ ,\"]*(nice\.org\.uk|auanet\.org|nccn\.org|aao\.org)", t), p


def test_ai_checks_are_never_called_clinician_review():
    assert all("AI" in r["ai_check"] for r in new_rows() if r["ai_check"])


def test_every_link_in_the_guides_leads_to_its_evidence():
    assert check_pages.check() == []
