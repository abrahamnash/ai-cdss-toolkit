"""Is it still honest? Keep these passing as you replace the invented parts. Add your own beside them."""
import re
import layer1_base as base, layer2_xai as xai, layer3_words as words, run
from cdss.translate import check_statements

SAFE = {r["fact"]: not r["stops_when"] for r in base.KIT["safety"]}

def test_it_answers_and_says_what_to_do_next(): a = base.ask(facts=SAFE); assert a.headline and a.next_steps and a.why
def test_nobody_knows_is_never_treated_as_no():
    if base.KIT["decision"]["kind"] != "where-how-fast": assert base.ask(facts={}).answer == "need_facts"
def test_a_blank_or_impossible_fact_stops_it():
    if base.KIT["decision"]["kind"] == "how-much-when": t, v = base.PERSON; assert base.ask((t, v[:-1] + [None]), SAFE).answer == "need_facts"; return
    x = list(base.PERSON); x[0] = 999; assert base.ask(x, SAFE).answer == "check_facts"
    if base.KIT["decision"]["kind"] != "what-is-wrong": x[0] = None; assert base.ask(x, SAFE).answer == "need_facts"      # that kind can sometimes answer with a gap, and says so
def test_a_safety_rule_outranks_the_model():
    r = base.KIT["safety"][0]; a = base.ask(facts={r["fact"]: r["stops_when"]}); k = base.KIT["decision"]["kind"]
    if k == "which-treatment": assert r["applies_to"] in a.numbers["barred"]
    elif k == "where-how-fast": assert a.answer != r["applies_to"].replace(" ", "_")
    else: assert a.answer == "stopped_by_rule"
def test_the_words_match_the_numbers(): a = base.ask(facts=SAFE); assert not check_statements(a.note()["note"], a.why)
def test_a_language_model_cannot_slip_in_a_number(): a = base.ask(facts=SAFE); assert "987" not in words.for_doctor(a, lambda p: "The chance is 987%.")
def test_the_patient_hears_no_numbers_and_no_verdict(): assert not re.search(r"\d", words.for_patient(base.ask(facts=SAFE)))
def test_the_reasons_were_tested(): assert xai.can_we_trust_it()
def test_invented_answers_say_so(): assert not base.KIT["status"].startswith("INVENTED") or "Made-up" in words.for_doctor(base.ask(facts=SAFE))
def test_the_page_builds(): assert "Shows why" in run.page(run.layers())
def test_no_clinician_is_claimed(): assert base.KIT["reviewed_by_clinician"] is None or len(base.KIT["reviewed_by_clinician"]) > 3
