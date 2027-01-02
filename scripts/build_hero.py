"""Draw assets/hero.svg, the moving picture at the top of README.md. GitHub plays CSS animation inside an SVG image. Run: python scripts/build_hero.py"""
import math, pathlib, random
ROOT = pathlib.Path(__file__).resolve().parents[1]; W, H, T = 1280, 620, 24; r = random.Random(4); INK, SOFT, BLUE, GOLD, RED, LINE, CARD = "#f3f0e9", "#9aa3ad", "#4b93e0", "#d3a72f", "#e25577", "#2b333d", "#151a20"
t = lambda x, y, s, c="", **k: f'<text x="{x}" y="{y}" class="{c}"' + "".join(f' {a.replace("_", "-")}="{b}"' for a, b in k.items()) + f">{s}</text>"
bar = lambda x, y, w, full, c: f'<rect x="{x}" y="{y}" width="{full}" height="12" rx="6" fill="{LINE}"/><rect x="{x}" y="{y}" width="{w}" height="12" rx="6" fill="{c}" class="grow" style="transform-origin:{x}px 0"/>'
X, Y = 700, 150
def choose(): return t(X, Y, "Restore the rhythm, or slow the rate?", "q") + t(X, Y+72, "Restore the rhythm", "b") + t(X+480, Y+72, "21%", "b", text_anchor="end") + bar(X, Y+88, 101, 480, BLUE) + t(X, Y+142, "Slow the rate", "s") + t(X+480, Y+142, "30%", "s", text_anchor="end") + bar(X, Y+158, 144, 480, SOFT) + t(X, Y+226, "This leans towards: restore the rhythm.", "a") + t(X, Y+262, "If it began 4.4 years ago, not 3.5, it would flip.", "s")
def allocate():
    o = t(X, Y, "Who goes to the operating room next?", "q")
    for k, (n, L) in enumerate((("Room 1", (227, 49, 49, 108)), ("Room 2", (108, 108, 108, 108, 48)))):
        x = X; o += t(X, Y+66+k*92, n, "s")
        for i, m in enumerate(L): o += f'<rect x="{x:.0f}" y="{Y+80+k*92}" width="{m-3}" height="44" rx="7" fill="{BLUE if (k, i) != (1, 0) else GOLD}" class="pop" style="animation-delay:{.12*i+.3*k:.2f}s"/>'; x += m
    return o + t(X, Y+268, "9 of 16 fit today. Start with the gold one.", "a")
def watch():
    o = t(X, Y, "Is this patient getting worse?", "q")
    for k, (n, f, v, c) in enumerate((("Breathing rate", lambda i: -4.2*i, "31", RED), ("Blood pressure", lambda i: 3.1*i, "82", RED), ("Oxygen level", lambda i: .3*i, "94", SOFT))): P = [(X+170+i*22, Y+62+k*56+f(i)*.5+r.uniform(-5, 5)) for i in range(12)]; o += t(X, Y+72+k*56, n, "s") + f'<polyline points="{" ".join(f"{a:.0f},{b:.0f}" for a, b in P)}" fill="none" stroke="{c}" stroke-width="3.5" stroke-linejoin="round" stroke-linecap="round" class="draw"/>' + t(X+480, Y+72+k*56, v, "b", text_anchor="end")
    return o + t(X, Y+240, "Look at this person now.", "a", style=f"fill:{RED}") + t(X, Y+274, "No answer in 15 minutes? It goes to the doctor on call.", "s")
def read():
    o = t(X, Y, "What does this picture show?", "q"); q = 13
    for i in range(17):
        for j in range(17): d = math.hypot(i-10.5, j-5.5); v = int(52+r.uniform(-20, 20)+112*math.exp(-d*d/5)); o += f'<rect x="{X+j*q}" y="{Y+34+i*q}" width="{q}" height="{q}" fill="rgb({v},{v},{v+5})"/>'
    return o + f'<circle cx="{X+5.9*q:.0f}" cy="{Y+34+11*q:.0f}" r="40" fill="none" stroke="{GOLD}" stroke-width="4" class="ring"/>' + t(X+262, Y+92, "Something is here.", "a") + t(X+262, Y+128, "It looked at the", "s") + t(X+262, Y+154, "circled place.", "s") + t(X+262, Y+196, "Check it yourself.", "b")
S = [("Treatment", choose()), ("Beds and lists", allocate()), ("Getting worse", watch()), ("Diagnosis", read())]; names = ["Risk", "Investigation", "Diagnosis", "Treatment", "Start or stop", "Dose", "Safety", "Consent", "Beds and lists", "Getting worse", "Follow-up"]; on = {n: i for i, (n, _) in enumerate(S)}; p = 100/len(S)
key = "".join(f"@keyframes k{i}{{{'' if i == 0 else f'0%,{i*p-.5:.1f}%{{opacity:0}}'}{f'{i*p+1.5:.1f}%' if i else '0%'},{(i+1)*p-1.5:.1f}%{{opacity:1}}{(i+1)*p:.1f}%,100%{{opacity:0}}}}@keyframes c{i}{{{'' if i == 0 else f'0%,{i*p-.5:.1f}%{{fill:{SOFT}}}'}{f'{i*p+1.5:.1f}%' if i else '0%'},{(i+1)*p-1.5:.1f}%{{fill:{GOLD}}}{(i+1)*p:.1f}%,100%{{fill:{SOFT}}}}}" for i in range(len(S)))
x, y, chips = 48, 430, ""
for n in names:
    w = 9.9*len(n)+26
    if x+w > 600: x, y = 48, y+44
    chips += f'<text x="{x}" y="{y}" class="chip"' + (f' style="animation:c{on[n]} {T}s infinite"' if n in on else "") + f">{n}</text>"; x += w
svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" role="img" aria-label="AI-CDSS toolkit. From one medical decision to a working tool. Example screens: choosing a treatment, planning operating rooms, watching a patient, and reading a picture.">
<style>text{{font-family:"Public Sans",-apple-system,"Segoe UI",Helvetica,Arial,sans-serif;fill:{INK};font-size:19px}}.h{{font-family:Newsreader,"Iowan Old Style",Georgia,serif;font-size:62px;font-weight:500;letter-spacing:-1px}}.l{{font-family:Newsreader,Georgia,serif;font-size:24px}}.s{{fill:{SOFT}}}.b{{font-weight:600}}.q{{font-size:23px;font-weight:600}}.a{{font-size:25px;font-weight:600}}.chip{{font-size:19px;font-weight:600;fill:{SOFT}}}
{"".join(f".v{i}{{opacity:{int(i == 0)};animation:k{i} {T}s infinite}}" for i in range(len(S)))}{key}
.ring{{animation:r 2s ease-in-out infinite alternate}}@keyframes r{{from{{stroke-width:2;opacity:.5}}to{{stroke-width:5;opacity:1}}}}
@media(prefers-reduced-motion:reduce){{*{{animation:none!important}}}}</style>
<rect width="{W}" height="{H}" rx="18" fill="#0b0e12"/>
<g transform="translate(48 62)"><rect y="-14" width="14" height="14" fill="{BLUE}"/><circle cx="32" cy="-7" r="7.5" fill="{GOLD}"/><path d="M56-15 64 0H48z" fill="{RED}"/><text x="80" y="0" class="l">AI-CDSS toolkit</text></g>
<text class="h" x="46" y="176">From one decision</text><text class="h" x="46" y="244">to a working tool.</text>
<text x="48" y="302" class="s" style="font-size:22px">Trained on your data. It shows its reasons,</text><text x="48" y="334" class="s" style="font-size:22px">says when it isn’t sure, and proves its worth.</text>
<text x="48" y="392" style="font-size:17px">Ready-made code for each clinical task</text>{chips}
<rect x="656" y="92" width="576" height="436" rx="24" fill="{CARD}" stroke="{LINE}"/>{"".join(f'<g class="v{i}">{s}</g>' for i, (_, s) in enumerate(S))}
<text x="1232" y="574" class="s" text-anchor="end" style="font-size:16px">Made-up patients. Research only.</text></svg>
'''
(ROOT/"assets/hero.svg").write_text(svg, encoding="utf-8"); print("assets/hero.svg", len(svg)//1024, "KB")
