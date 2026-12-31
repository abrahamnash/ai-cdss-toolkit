"""Draw where-data-is.svg from datasets.csv. Run: python make_picture.py"""
import csv
from collections import Counter
from pathlib import Path

HERE = Path(__file__).parent
rows = list(csv.DictReader(open(HERE / "datasets.csv", encoding="utf-8")))
looked = [r for r in rows if r["status"] != "not started"]
INK, SOFT, BLUE, ORANGE = "#191919", "#666666", "#257de0", "#f47230"
W, out = 960, []


def text(x, y, s, size=15, fill=INK, anchor="start", weight="normal"):
    s = s.replace("&", "&amp;").replace("<", "&lt;")
    out.append(f'<text x="{x}" y="{y}" font-size="{size}" fill="{fill}" text-anchor="{anchor}" font-weight="{weight}">{s}</text>')


def bar(x, y, w, fill):
    out.append(f'<rect x="{x:.1f}" y="{y}" width="{max(w, 2):.1f}" height="18" rx="3" fill="{fill}"/>')


def is_open(r):
    return r["access"].startswith("open now")


text(24, 40, "Medical data is plentiful for pictures and thin for treatment choices", 22, weight="bold")

y = 84
text(24, y, f"What the {len(rows)} datasets hold", 17, weight="bold")
kinds = Counter(r["kind"] for r in rows).most_common()
for name, n in kinds:
    y += 28
    text(290, y, name, anchor="end")
    bar(302, y - 14, n * 5.4, BLUE)
    text(302 + max(n * 5.4, 2) + 8, y, str(n))

y += 58
text(24, y, f"Which decisions the {len(looked)} we looked up could help with", 17, weight="bold")
y += 24
text(24, y, "One dataset can count in more than one row. Treatment, dose and change were looked up first, so they get a head start.", 13, SOFT)
y += 26
bar(302, y - 14, 18, BLUE); text(328, y, "Open now")
bar(420, y - 14, 18, ORANGE); text(446, y, "Needs an account, a form or approval")
text(936, y, "Share of all decisions", 13, SOFT, "end")
actions = [("Choose a treatment", "choose a treatment", "47%"), ("How much, when, how long", "how much, when, how long", "18%"),
           ("Order another test?", "order another test", "17%"), ("Where, how fast, by whom", "where, how fast, by whom", "8%"),
           ("Name the problem", "name the problem", "6%")]
for label, key, share in actions:
    y += 30
    hit = [r for r in looked if key in r["actions"]]
    a = sum(map(is_open, hit)); b = len(hit) - a
    text(290, y, label, anchor="end")
    x = 302
    if a:
        bar(x, y - 14, a * 13, BLUE); x += a * 13 + 2
    if b:
        bar(x, y - 14, b * 13, ORANGE); x += b * 13
    text(x + 8, y, f"{a} open, {b} not")
    text(936, y, share, anchor="end")

treat = [r for r in looked if "choose a treatment" in r["actions"]]
fair = [r for r in treat if is_open(r) and r["treatment_information"] == "randomised trial, treatment in the file"]
y += 34
out.append(f'<rect x="24" y="{y}" width="912" height="88" rx="8" fill="#f3f3f3"/>')
text(44, y + 34, f"The gap: {len(fair)} of {len(treat)}", 20, weight="bold")
text(44, y + 62, "sets on choosing a treatment has all three: treatment picked by chance, written in the file, and open today.")
H = y + 112
desc = (f"Bars show what {len(rows)} datasets hold: " + ", ".join(f"{k} {n}" for k, n in kinds) +
        f". Of {len(treat)} looked-up datasets on choosing a treatment, {len(fair)} is a random trial with the treatment in an open file.")
svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" role="img" font-family="Helvetica, Arial, sans-serif">'
       f"<title>Where medical data is plentiful and where it is missing</title><desc>{desc}</desc>"
       f'<rect width="{W}" height="{H}" fill="#ffffff"/>' + "\n".join(out) + "</svg>\n")
(HERE / "where-data-is.svg").write_text(svg, encoding="utf-8")
print(len(rows), len(looked), len(treat), [r["id"] for r in fair])
