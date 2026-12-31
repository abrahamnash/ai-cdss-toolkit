"""Checks that the library tables stay clean: no repeats, no blanks where a reader needs a fact."""
import csv
from pathlib import Path

LIB = Path(__file__).resolve().parents[1] / "landscape" / "library"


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
