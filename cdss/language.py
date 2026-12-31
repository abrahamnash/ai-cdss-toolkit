"""Layer 3, plain language. A language model may word the note, but only from layer 2, and only if the check passes."""
import json
from .check import check_note

def table(e):
    """The safe fallback: the explanation as a plain list."""
    L = [f"{e['outcome']}: risk {e['risk_percent']}%. Answer: {e['answer']}."]
    L += [f"- {f['name']} {f['value']}{' ' + f['unit'] if f['unit'] else ''} {f['direction']} the risk." for f in e["factors"]]
    L += [f"- Unlike the patients it learned from: {u}." for u in e["unusual"]]
    return "\n".join(L)

def build_prompt(e):
    return ("Write two or three short sentences for a busy doctor, using ONLY the data below.\n"
            "Give the risk as a percentage. Name each factor exactly as written, with its value, and say whether it raises or lowers the risk.\n"
            "If the answer is 'not sure', say so. If anything is listed as unusual, say the patient differs from those the model learned from.\n"
            "Do not add causes, diagnoses, advice or any number that is not in the data.\n\n" + json.dumps(e, indent=1))

def write_note(e, llm=None):
    """Return {'note', 'source', 'problems'}. `llm` is any function that takes a prompt and returns text."""
    if llm is None:
        return {"note": table(e), "source": "table", "problems": []}
    note = llm(build_prompt(e))
    problems = check_note(note, e)
    return {"note": table(e), "source": "table", "problems": problems} if problems else {"note": note, "source": "language model", "problems": []}
