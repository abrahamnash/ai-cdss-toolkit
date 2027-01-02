"""library/by-task: every source is real in shape, everything marked Used truly runs, and the pages match the files they come from."""
import ast, collections, importlib.util, json, pathlib, re, sys
import pytest

ROOT = pathlib.Path(__file__).resolve().parents[1]; HERE = ROOT / "library/by-task"
spec = importlib.util.spec_from_file_location("by_task_build", HERE / "build.py"); B = importlib.util.module_from_spec(spec); spec.loader.exec_module(B)
ROWS = B.read_sources(); WORDS = json.loads((HERE / "pages.json").read_text(encoding="utf-8")); USED = [r for r in ROWS if r["use"] == "Used"]
where = lambda r: tuple(r["where_in_our_code"].split(", "))


def functions(path):
    """Every function and method in a file, by name: `bootstrap`, `Tool.fit`."""
    out = set()
    for n in ast.parse((ROOT / path).read_text(encoding="utf-8")).body:
        if isinstance(n, ast.FunctionDef): out.add(n.name)
        if isinstance(n, ast.ClassDef): out |= {f"{n.name}.{m.name}" for m in n.body if isinstance(m, ast.FunctionDef)}
    return out


@pytest.mark.parametrize("r", USED, ids=lambda r: f"{r['task']}: {r['name']}")
def test_used_names_a_real_function(r):
    path, name = where(r); assert (ROOT / path).is_file(), path; assert name in functions(path), f"{path} has no {name}"


@pytest.mark.skipif(sys.version_info < (3, 11), reason="needs the full names of functions")
@pytest.mark.parametrize("task", B.JOURNEY)
def test_used_truly_runs(task):
    """Learn, test and answer with this tool, and note each of our functions as it is called. A source is Used only if its function is among them."""
    from scaffolds import load
    from scaffolds.core import split
    from scaffolds.project import card, from_fhir
    c = json.loads((ROOT / f"scaffolds/{task}/example/config.json").read_text(encoding="utf-8")); tool = load(task)(c); rows = tool.made_up(); seen = set()
    def note(frame, event, arg):
        f = frame.f_code
        if event == "call" and f.co_filename.startswith(str(ROOT)): seen.add((pathlib.Path(f.co_filename).relative_to(ROOT).as_posix(), f.co_qualname))
    old = sys.getprofile(); sys.setprofile(note)
    try:
        learn, tune, held = split(rows, tool.keep_together); tool.fit(learn, tune); tool.test(held); [tool.decide(tool.example(held, k)) for k in range(3)]
        if any(where(r)[1] == "from_fhir" for r in USED if r["task"] == task):        # the doorway into the record: results in, a card out
            facts = [{**f, "fhir": f"code-{i}"} for i, f in enumerate(c["facts"])]; mid = lambda f: 1. if f.get("unit") == "yes/no" else sum(f.get("usual") or [2, 8]) / 2
            bundle = {"entry": [{"resource": {"resourceType": "Observation", "status": "final", "code": {"coding": [{"code": f["fhir"]}]}, "valueQuantity": {"value": mid(f), "unit": f.get("unit", "")}, "effectiveDateTime": "2026-01-01"}} for f in facts]}
            a = tool.decide(from_fhir(bundle, {**c, "facts": facts})); assert a.answer not in ("need_facts", "check_facts") and card(a, c)["cards"]
    finally: sys.setprofile(old)
    for r in USED:
        if r["task"] == task and not where(r)[0].startswith("scaffolds/real/"): assert where(r) in seen, f"{r['name']} is marked Used, and {where(r)[1]} never ran"


def test_used_data_has_a_result():
    """A dataset is Used only if scaffolds/real holds what the tool scored on it."""
    real = json.loads((ROOT / "scaffolds/real/results.json").read_text(encoding="utf-8")); assert {r["task"] for r in USED if r["type"] == "data"} == set(real)


@pytest.mark.parametrize("task", B.JOURNEY)
def test_every_task_is_complete(task):
    mine = [r for r in ROWS if r["task"] == task]; use = collections.Counter(r["use"] for r in mine)
    assert (HERE / f"{task}.md").is_file() and use["Used"] >= 3 and use["Read"] and use["Worth adding"] and any(r["type"] == "data" for r in mine)
    assert len(WORDS[task]["moments"]) == 3 and len(WORDS[task]["jobs"]) >= 3; keys = {"job", "size", "look_in", "search_for", "good_looks_like", "how_to_add"}; assert all(set(j) == keys and all(j.values()) for j in WORDS[task]["jobs"])


def test_rows_are_clean():
    assert len({(r["task"], r["name"]) for r in ROWS}) == len(ROWS), "the same source twice in one task"
    for r in ROWS:
        assert re.fullmatch(r"https?://[\w.-]+\.[a-z]{2,}(/[^\s|]*)?", r["link"]), r["link"]; assert not re.search(r"[\n|]", "".join(r.values())), r["name"]
        if "doi.org" in r["link"]: assert re.fullmatch(r"https://doi\.org/10\.\d{4,9}/\S+", r["link"]), r["link"]
        if r["use"] != "Used" and r["type"] == "code": assert r["licence"] and r["can_i_build_on_it"], r["name"]
        assert not re.search(r"no licence", r["licence"], re.I) or r["can_i_build_on_it"] == "Ask the authors first", r["name"]


def test_diagrams_stay_small():
    for t in B.JOURNEY: d = (HERE / f"{t}.md").read_text(encoding="utf-8").split("```mermaid")[1].split("```")[0]; assert len(re.findall(r"\b[A-Z][\[(]+\"", d)) <= 9, t


def test_pages_match_the_files():
    """If this fails, run: python library/by-task/build.py"""
    for name, text in B.files().items(): assert (HERE / name).read_text(encoding="utf-8") == text, f"{name} is out of date"


def test_links_inside_the_repo_work():
    for f in HERE.glob("*.md"):
        for link in re.findall(r"\]\((?!http|#)([^)#]+)", f.read_text(encoding="utf-8")): assert (HERE / link).exists(), f"{f.name}: {link}"
