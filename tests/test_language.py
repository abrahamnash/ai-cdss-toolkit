"""The language layer may explain the reasons, and the jargon. It may never add to them."""
import json, pathlib, sys
sys.path[:0] = [str(pathlib.Path(__file__).resolve().parents[1]), str(pathlib.Path(__file__).resolve().parents[1] / "examples")]
from cdss import TERMS, Explainer, answer_question, explain_term, translate

S = translate.from_attributions([.2, -.1], ["temperature", "age"], [101.2, 44], {"temperature": "°F"})

def test_every_term_has_a_meaning_and_a_warning(): assert all(len(m) > 20 and len(w) > 10 for m, w in TERMS.values()) and all(explain_term(t)["note"] for t in TERMS)
def test_the_warning_always_survives():
    g = explain_term("counterfactual", "patient", lambda p: "It is the smallest change that would flip the answer."); assert g["source"] == "language model" and TERMS["counterfactual"][1] in g["note"]
def test_made_up_numbers_are_dropped():
    for bad in ("It is right 95% of the time.", ""): assert explain_term("counterfactual", "patient", lambda p: bad)["source"] == "fixed sentences"
def test_follow_up_questions_need_a_real_source():
    say = lambda n, u: lambda p: json.dumps({"note": n, "used": u}); q = "Why is the risk high?"
    assert answer_question(q, S, say("The temperature pushed it up.", S[0]["plain"]))["source"] == "language model"
    for n, u in (("The temperature pushed it up.", "Doctors know fever matters."), ("You should start treatment.", S[0]["plain"]), ("The chance is 73%.", S[0]["plain"]), (None, None)): assert answer_question(q, S, say(n, u))["source"] == "fixed sentences"
    assert answer_question(q, S, lambda p: "hello")["source"] == "fixed sentences"
