"""Draw assets/hero.svg, the moving picture at the top of README.md. Run: python scripts/build_hero.py

The eleven clinical tasks hang on one thin line. Four of them light up in turn, and the line runs on to the example tool for that task.
GitHub plays CSS animation inside an SVG image but blocks web fonts there, so most people see their own system font. Ink and grey only:
blue, gold and red are kept for how far AI should go, as in brand.py.
"""
import math, pathlib, random
ROOT = pathlib.Path(__file__).resolve().parents[1]; W, H, T = 1280, 640, 24; r = random.Random(4); BG, INK, SOFT, LINE, CARD = "#0b0e12", "#f3f0e9", "#a7adb4", "#2a3038", "#151a20"
BLUE, GOLD, RED = "#5b9df0", "#e0ae3a", "#f0616d"          # only in the logo
X, Y, C = 804, 158, 392                                       # the example screen: left edge, first line, width
t = lambda x, y, s, c="", **k: f'<text x="{x:.0f}" y="{y:.0f}" class="{c}"' + "".join(f' {a.replace("_", "-")}="{b}"' for a, b in k.items()) + f">{s}</text>"
bar = lambda y, share, c: f'<rect x="{X}" y="{y}" width="{C}" height="10" rx="5" fill="{LINE}"/><rect x="{X}" y="{y}" width="{C*share:.0f}" height="10" rx="5" fill="{c}"/>'
right = dict(text_anchor="end")


def choose():
    return (t(X, Y, "Restore the rhythm,", "q") + t(X, Y+28, "or slow the rate?", "q") + t(X, Y+92, "Restore the rhythm", "b") + t(X+C, Y+92, "21%", "b", **right) + bar(Y+106, .21, INK)
            + t(X, Y+154, "Slow the rate", "s") + t(X+C, Y+154, "30%", "s", **right) + bar(Y+168, .30, "#6f767e") + t(X, Y+212, "Stroke, heart failure or death in five years", "s")
            + t(X, Y+268, "Leans to: restore the rhythm.", "a") + t(X, Y+300, "Begun 4.4 years ago, not 3.5, it would flip.", "s"))


def allocate():
    o = t(X, Y, "Who goes to the operating", "q") + t(X, Y+28, "room next?", "q")
    for k, (n, L) in enumerate((("Room 1", (227, 49, 49, 108)), ("Room 2", (108, 108, 108, 108, 48)))):
        x = X; o += t(X, Y+84+k*84, n, "s")
        for i, m in enumerate(L):
            m *= C/480; first = (k, i) == (1, 0); o += f'<rect x="{x:.0f}" y="{Y+96+k*84}" width="{m-3:.0f}" height="38" rx="6" fill="{INK if first else "#6f767e"}"/>' + (f'<text x="{x+m/2-1:.0f}" y="{Y+121+k*84}" text-anchor="middle" style="fill:{BG};font-weight:600">Next</text>' if first else ""); x += m
    return o + t(X, Y+268, "9 of 16 fit today.", "a") + t(X, Y+300, "Start with the one marked Next.", "s")


def watch():
    o = t(X, Y, "Is this patient", "q") + t(X, Y+28, "getting worse?", "q")
    for k, (n, f, v, c) in enumerate((("Breathing rate", lambda i: -4.2*i, "31 /min", INK), ("Blood pressure", lambda i: 3.1*i, "82 mmHg", INK), ("Oxygen level", lambda i: .3*i, "94%", "#6f767e"))):
        P = [(X+142+i*13.5, Y+88+k*56+f(i)*.5+r.uniform(-5, 5)) for i in range(12)]; o += t(X, Y+94+k*56, n, "s") + f'<polyline points="{" ".join(f"{a:.0f},{b:.0f}" for a, b in P)}" fill="none" stroke="{c}" stroke-width="3" stroke-linejoin="round" stroke-linecap="round"/>' + t(X+C, Y+94+k*56, v, "b", **right)
    return o + t(X, Y+268, "Look at this person now.", "a") + t(X, Y+300, "No answer in 15 minutes? It calls for help.", "s")


def read():
    o = t(X, Y, "What does this picture show?", "q"); q = 11
    for i in range(17):
        for j in range(17): d = math.hypot(i-10.5, j-5.5); v = int(52+r.uniform(-20, 20)+112*math.exp(-d*d/5)); o += f'<rect x="{X+j*q}" y="{Y+34+i*q}" width="{q+.5}" height="{q+.5}" fill="rgb({v},{v},{v+4})"/>'
    return o + f'<circle cx="{X+5.9*q:.0f}" cy="{Y+34+11*q:.0f}" r="34" fill="none" stroke="{INK}" stroke-width="3" class="ring"/>' + t(X+208, Y+96, "It looked at the", "s") + t(X+208, Y+122, "circled place.", "s") + t(X, Y+268, "Something is here.", "a") + t(X, Y+300, "Check it yourself.", "s")


TASKS = ["Risk and prognosis", "Investigation", "Diagnosis", "Treatment", "Start, stop or wait", "Dose", "Safety and eligibility", "Consent and goals of care", "Beds and waiting lists", "Getting worse", "Follow-up"]
S = [("Treatment", choose()), ("Beds and waiting lists", allocate()), ("Getting worse", watch()), ("Diagnosis", read())]; on = {n: i for i, (n, _) in enumerate(S)}; p = 100/len(S)
key = "".join(f"@keyframes k{i}{{{'' if i == 0 else f'0%,{i*p-.5:.1f}%{{opacity:0}}'}{f'{i*p+1.5:.1f}%' if i else '0%'},{(i+1)*p-1.5:.1f}%{{opacity:1}}{(i+1)*p:.1f}%,100%{{opacity:0}}}}" for i in range(len(S)))
LX, TOP, GAP = 478, 104, 43; chain = f'<path d="M{LX} {TOP}V{TOP+GAP*(len(TASKS)-1)}" stroke="{INK}" stroke-opacity=".4" stroke-width="1.5"/>'
for k, n in enumerate(TASKS):
    y = TOP+GAP*k; chain += f'<circle cx="{LX}" cy="{y}" r="4.5" fill="{BG}" stroke="{SOFT}" stroke-width="1.5"/>' + t(LX+20, y+6, n, "s")
    if n in on: chain += f'<g class="v{on[n]}"><rect x="{LX+16}" y="{y-14}" width="240" height="28" fill="{BG}"/><circle cx="{LX}" cy="{y}" r="7" fill="{INK}"/><path d="M{LX+30+9.6*len(n):.0f} {y}H768" stroke="{INK}" stroke-width="2"/>{t(LX+20, y+6, n, "b")}</g>'
svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" role="img" aria-label="AI-CDSS Toolkit. One decision, one tool. Eleven clinical tasks hang on one line: {", ".join(n.lower() for n in TASKS)}. The line runs on to example screens for treatment, operating rooms, a patient getting worse, and reading a picture. All patients are made up.">
<style>text{{font-family:"Hanken Grotesk",system-ui,-apple-system,"Segoe UI",Helvetica,Arial,sans-serif;fill:{INK};font-size:18px}}.h{{font-size:60px;font-weight:600;letter-spacing:-1.8px}}.l{{font-size:23px;font-weight:600;letter-spacing:-.3px}}.s{{fill:{SOFT}}}.b{{font-weight:600}}.q{{font-size:23px;font-weight:600;letter-spacing:-.3px}}.a{{font-size:24px;font-weight:600;letter-spacing:-.3px}}
{"".join(f".v{i}{{opacity:{int(i == 0)};animation:k{i} {T}s infinite}}" for i in range(len(S)))}{key}
.ring{{animation:r 2s ease-in-out infinite alternate}}@keyframes r{{from{{stroke-width:2;opacity:.5}}to{{stroke-width:4;opacity:1}}}}
@media(prefers-reduced-motion:reduce){{*{{animation:none!important}}}}</style>
<rect width="{W}" height="{H}" rx="14" fill="{BG}"/>
<g transform="translate(48 58)"><path d="M0-13h14v14H0z" fill="{BLUE}"/><circle cx="31" cy="-6" r="7.5" fill="{GOLD}"/><path d="M55-14 63 1H47z" fill="{RED}"/><text x="78" y="2" class="l">AI-CDSS Toolkit</text></g>
<text class="h" x="45" y="214">One decision.</text><text class="h" x="45" y="280">One tool.</text>
<text x="48" y="340" class="s" style="font-size:20px">Clinical AI in three layers. It works</text><text x="48" y="369" class="s" style="font-size:20px">the answer out, shows why, and</text><text x="48" y="398" class="s" style="font-size:20px">puts it in words.</text><text x="48" y="427" class="s" style="font-size:20px">The clinician decides.</text>
<text x="48" y="582" class="s">Made-up patients. Research only.</text>
{chain}
<rect x="768" y="92" width="464" height="456" rx="14" fill="{CARD}" stroke="{LINE}"/>{"".join(f'<g class="v{i}">{s}</g>' for i, (_, s) in enumerate(S))}</svg>
'''
(ROOT/"assets/hero.svg").write_text(svg, encoding="utf-8"); print("assets/hero.svg", len(svg)//1024, "KB")
