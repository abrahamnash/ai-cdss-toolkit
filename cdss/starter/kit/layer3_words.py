"""Layer 3, language: says it plainly. Fixed sentences first, and they need no AI.

`llm` is any function that takes a prompt and returns text. Whatever it writes is checked, and thrown out if it adds or changes anything.
"""
from cdss import TERMS, answer_question, explain_term
from data.invented import KIT

MADE_UP = "Made-up example, not medicine: " if KIT["status"].startswith("INVENTED") else ""   # goes away only when kit.json stops saying INVENTED

def for_doctor(answer, llm=None): return f"{MADE_UP}{answer.headline} {answer.note(llm)['note']}".strip()

def for_patient(answer):
    """No numbers and no jargon. It never announces a decision, because a person hasn't made one yet."""
    if answer.unknown: return "Your doctor is working out what is best for you, and needs to know a little more first. They will talk it through with you."
    return "Your doctor has looked at your results and is weighing up the choices. They will explain what they think, and ask what matters most to you."

def explain(word, llm=None): return explain_term(word, "doctor", llm)["note"]
def follow_up(question, answer, llm): return answer_question(question, answer.why, llm)["note"]
WORDS = list(TERMS)
