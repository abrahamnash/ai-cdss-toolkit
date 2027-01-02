"""The four knowledge pages stay plain and honest: `python -m pytest -q explore`"""
import json, pathlib, re, sys
HERE = pathlib.Path(__file__).resolve().parent; ROOT = HERE.parent; sys.path.insert(0, str(HERE)); import library
PAGES = [HERE / "index.html", ROOT / "library/labs/template.html", ROOT / "open-data/catalog/index.html"]
own = lambda p: re.sub(r"<!--(brand|foot)-->.*?<!--/\1-->", "", p.read_text(encoding="utf-8"), flags=re.S)
rows = lambda: json.loads((HERE / "library.js").read_text(encoding="utf-8").split("const LIB=")[1].rstrip().rstrip(";"))


def test_licences_are_said_in_plain_words():
    say = library.licence; assert say("MIT") == say("Apache-2.0") == "You can build a product with it"; assert say("GPL (>= 2) (R package DESCRIPTION file)").endswith("share your changes")
    assert say("CC BY-NC") == say("other: MIT for non-commercial use only, Duke licence for the rest") == "Research only"; assert say("None found") == say("") == "No licence: ask first"; assert say("Not stated in the abstract") == ""


def test_used_read_and_worth_adding_are_never_blurred():
    R = rows(); use = library.ours(); assert all(r[8] == use(r[2]) for r in R) and {r[8] for r in R} == {-1, 0, 1, 2}
    told = {x["link"]: 9 for x in library.sources()}
    for x in library.sources(): told[x["link"]] = min(told[x["link"]], library.USE.index(x["use"]))
    at = {r[2]: r[8] for r in R}; assert not [u for u, v in told.items() if at.get(u) != v], "the hand-made table and the search disagree"


def test_the_story_uses_the_same_three_words_as_the_search():
    at = {r[2].lower(): r[8] for r in rows()}; t = (HERE / "index.html").read_text(); t = t[t.index('class="steps"'):t.index('class="all"')]; n = 0
    for word, body in re.findall(r"<dt>(.*?)</dt><dd>(.*?)</dd>", t):
        for u in re.findall(r'href="([^"]+)"', body):
            if word == "Our code": assert (ROOT / u.split("/blob/main/")[1]).exists(), u
            else: assert at.get(u.lower()) == library.USE.index(word), (word, u); n += 1
    assert n > 12


def test_every_row_has_a_link_a_kind_and_known_tasks_and_is_listed_once():
    R = rows(); assert all(r[2].startswith("http") and r[3] in range(5) and set(r[4]) <= set(range(11)) for r in R); assert len({r[2].lower().rstrip("/") for r in R}) == len(R)


def test_the_first_list_is_in_the_library():
    links = {r[2] for r in rows()}; start = re.search(r"const START=\[(.*?)\]", (HERE / "page.js").read_text(), re.S)[1]; assert not [u for u in re.findall(r"'(http[^']+)'", start) if u not in links]


def test_old_addresses_still_lead_somewhere():
    t = (HERE / "index.html").read_text(); assert "data:'../open-data/catalog/'" in t and "map/hospitals.html" in t and 'id="v-library"' in t; assert "clinical-decision-atlas/tools/" in (ROOT / "projects/index.html").read_text()


def test_the_mark_colours_and_old_words_stay_out():
    for p in PAGES:
        t = own(p); assert not re.search(r"var\(--[ABC]\)|fonts\.googleapis|Newsreader|Public Sans", t), p
        assert not re.search(r"\b(SHAP|XAI|scaffold|recipe|by vein|drip to tablet|black box|What exists)\b(?![^<]*\.(py|md))", re.sub(r"<script.*?</script>|<style.*?</style>|(href|src)=\"[^\"]*\"", "", t, flags=re.S), re.I), p
