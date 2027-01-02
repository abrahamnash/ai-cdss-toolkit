"""Safety rules that a person wrote. They outrank every model.

In config.json, for `choose`, `time`, `test`, `dose` and `estimate`:

    "never_if": [{"if": "heart rate > 100", "never": "Switch to tablets today", "because": "The infection may not be settled", "source": null}]

`never` names a choice, a list of choices, or "anything", which stops the tool. Optional: `instead` (the headline to show), `do` (the first next step)
and `until` (the rule ends once this test is back). Rules are read, never run as code. The reason is always shown first.
"""
import operator, re

OPS = {"<=": operator.le, ">=": operator.ge, "!=": operator.ne, "<": operator.lt, ">": operator.gt, "=": operator.eq}


def parse(text, facts):
    """'age >= 65 and platelets < 50' as a list of (fact, sign, number). Plain reading: nothing in the file is ever run as code."""
    out = []
    for part in re.split(r"\s+and\s+(?=.+?[<>=!])", text.strip()):
        m = re.fullmatch(r"(.+?)\s*(<=|>=|!=|<|>|=)\s*(-?\d+(?:\.\d+)?|yes|no)", part.strip())
        if not m: raise ValueError(f"Can't read this rule: {part!r}. Write it as: fact < number.")
        f = m[1].strip()
        if f not in facts: raise ValueError(f"The rule uses '{f}', which isn't in the list of facts.")
        out.append((f, m[2], {"yes": 1., "no": 0.}.get(m[3]) if m[3] in ("yes", "no") else float(m[3])))
    return out


def unit(u, v): return u[:-1] if float(v) == 1 and u in ("weeks", "days", "months", "years", "hours", "points", "meters") else u


SAYS = {"<=": "is {} or less", ">=": "is {} or more", "<": "is under {}", ">": "is over {}", "=": "is {}", "!=": "isn't {}"}


def aloud(text, facts):
    """A rule as people say it: 'the heart rate is over 100'."""
    return " and ".join(f"the {f} {SAYS[o].format(w)}" for (f, o, _), w in zip(parse(text, facts), re.findall(r"(?:<=|>=|!=|<|>|=)\s*(-?\d+(?:\.\d+)?|yes|no)", text)))


class Never:
    """The never_if list, checked when the tool starts, so a typing slip is found before anyone relies on a rule."""
    def __init__(self, rules, facts, choices, units=None):
        self.units, self.rules = units or {}, []
        for r in rules or []:
            if not r.get("if") or not r.get("never") or not r.get("because"): raise ValueError("Each rule in never_if needs `if`, `never` and `because`.")
            out = [r["never"]] if isinstance(r["never"], str) else list(r["never"])
            for o in out + ([r["until"]] if r.get("until") else []):
                if o != "anything" and o not in choices: raise ValueError(f"A safety rule names '{o}', which isn't one of the choices: {', '.join(choices)}.")
            self.rules.append({**r, "out": out, "test": parse(r["if"], facts)})

    def __bool__(self): return bool(self.rules)

    def hits(self, case):
        """The rules that hold for this person. A blank fact can't set one off, so the tool asks for blanks before it comes here."""
        return [r for r in self.rules if (not r.get("until") or case.get(r["until"]) is None) and all(case.get(f) is not None and OPS[o](float(case[f]), v) for f, o, v in r["test"])]

    def reason(self, r, case):
        """Why, and the fact that set it off: 'Safety rule: the infection may not be settled. Heart rate: 110 a minute.'"""
        said = lambda f: f"{f[0].upper() + f[1:]}: {('yes' if case[f] else 'no') if self.units.get(f) == 'yes/no' else format(float(case[f]), 'g') + (' ' + unit(self.units[f], case[f]) if self.units.get(f) else '')}".replace(" %", "%")
        facts = ". ".join(said(f) for f in dict.fromkeys(f for f, _, _ in r["test"])); b = r["because"].rstrip("."); return f"Safety rule: {b[0].lower() + b[1:] if not b[1:2].isupper() else b}. {facts}."

    def no_source(self): return [r["if"] for r in self.rules if not r.get("source")]
