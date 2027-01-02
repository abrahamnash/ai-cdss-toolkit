"""Scaffolds for AI decision support: ready-made code for each kind of medical decision. See README.md."""
import importlib
NAMES = {"estimate": "How likely is it?", "choose": "This or that?", "time": "Start, wait, stop, or check again when?", "dose": "How much, and when to adjust?", "test": "Would one more test change the plan?", "read": "What does this scan, trace or note show?", "allocate": "Who goes next, and who gets the bed?", "check": "Is it safe, and do they qualify?", "watch": "Is it time to call for help?", "chase": "Who follows this up, and has it been lost?", "agree": "What does this person want?"}
# what a clinician would call it. The code name is the key
CLINICAL = {"estimate": "Risk and prognosis", "choose": "Treatment, or place of care", "time": "Start, stop or wait", "dose": "Dose", "test": "Investigation", "read": "Diagnosis", "allocate": "Beds and waiting lists", "check": "Safety and eligibility", "watch": "Getting worse", "chase": "Follow-up", "agree": "Consent and goals of care"}
JOURNEY = ["estimate", "test", "read", "choose", "time", "dose", "check", "agree", "allocate", "watch", "chase"]   # the order a patient meets them

def load(name):
    """The scaffold's class. load("choose")(config) makes one."""
    if name not in NAMES: raise ValueError(f"No scaffold called {name}. Choose from: {', '.join(NAMES)}.")
    return importlib.import_module(f"scaffolds.{name}.scaffold").Tool
