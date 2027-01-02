"""Every kind of decision becomes a kit that runs and passes its own tests."""
import json, os, pathlib, subprocess, sys
import pytest
from cdss.starter import KINDS, atlas, find, make, plan

ROOT = pathlib.Path(__file__).resolve().parents[1]; ENV = {**os.environ, "PYTHONPATH": str(ROOT)}

@pytest.mark.parametrize("kind", KINDS)
def test_a_new_kit_runs_and_passes_its_own_tests(kind, tmp_path):
    d = next(r for r in atlas() if r["kind"] == KINDS[kind]); to = make(d, tmp_path / "kit")
    out = subprocess.run([sys.executable, "run.py", "--page"], cwd=to, env=ENV, capture_output=True, text=True); assert out.returncode == 0, out.stderr; assert all(x in out.stdout for x in ("1. WORKS IT OUT", "2. SHOWS WHY", "3. PUTS IT IN WORDS", "Made-up")); assert (to / "page.html").exists()
    t = subprocess.run([sys.executable, "-m", "pytest", "-q", "-p", "no:cacheprovider"], cwd=to, env=ENV, capture_output=True, text=True); assert t.returncode == 0, t.stdout[-1500:]

def test_every_atlas_decision_can_be_planned(): assert len([plan(r) for r in atlas()]) == 12810
def test_nothing_in_a_plan_claims_to_be_checked(): K = plan(atlas()[0]); assert K["reviewed_by_clinician"] is None and K["status"].startswith("INVENTED") and all(f["source"] is None for f in K["facts"])
def test_it_never_overwrites(tmp_path):
    d = atlas()[0]; make(d, tmp_path / "k")
    with pytest.raises(FileExistsError): make(d, tmp_path / "k")
def test_search_puts_the_right_decision_near_the_top(): assert "infect-027" in [r["id"] for r in find("switch intravenous to oral antibiotics")][:3]
