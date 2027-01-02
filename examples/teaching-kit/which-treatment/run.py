"""One command: python examples/teaching-kit/which-treatment/run.py

Makes invented people, learns from two sets, checks the kit on a third, prints six example answers, and writes the card to out/card.html.
    --same     an invented world where the medicines work equally well for everyone. Watch the kit say so
    --serve    also start a local CDS Hooks server on invented data
"""
import pathlib, sys
HERE = pathlib.Path(__file__).resolve().parent; sys.path.insert(0, str(HERE.parent))
from load import load

def main(args=()):
    K = load(HERE.name); M = K.make_patients; world = "same" if "--same" in args else "differs"; print("Learning from invented people. About 15 seconds.\n")
    kit = K.Kit().fit(M.cohort(world=world), M.trial_one(world=world)); K.proof.prove(kit, M.trial_two(world=world)); print("IS IT WORTH USING? Checked on a second invented trial it never saw.\n"); [print("- " + l) for l in K.proof.in_words(kit)]; people = []
    for name, (x, answers) in M.EXAMPLES.items():
        a = kit(x, answers); people.append((name, x, a)); print(f"\n{'=' * 100}\n{name.upper()}: " + ", ".join(f"{n} {v:g}" for n, v in zip(kit.names, x)) + "\n\n" + a.text())
        if a.numbers.get("checked") and a.answer != "need_facts": print("How it was checked: " + a.numbers["checked"])
        if a.numbers.get("cautions"): print("Be careful: " + " ".join(a.numbers["cautions"]))
    print(f"\n{'=' * 100}\nCAN THE REASONS BE TRUSTED?"); [print(f"- {k}: {v}") for k, v in K.layer2_xai.report(kit, M.trial_two(world=world)["X"]).items()]
    out = HERE / "out"; out.mkdir(exist_ok=True); (out / "card.html").write_text(K.card.page(kit, people), encoding="utf-8"); print(f"\nThe card: {out / 'card.html'}. Open it in a browser.")
    if "--serve" in args: K.connect.serve(kit)
    return kit, people

if __name__ == "__main__": main(sys.argv[1:])
