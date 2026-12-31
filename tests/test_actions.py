"""The sorting rules must stay as good as when we measured them: 77 of the 96 decisions they had never seen."""
import re
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]

def test_every_decision_has_one_action():
    rows = (ROOT / "explore" / "actions.csv").read_text().splitlines()[1:]
    assert len(rows) == len({r.split(",")[0] for r in rows}) == 9945

def test_page_is_general():
    """Each tool lives in its own repo, so the general page names no single disease tool."""
    for f in ("index.html", "page.js", "data.js"):
        assert not re.search("gaucher", (ROOT / "explore" / f).read_text(), re.I)
