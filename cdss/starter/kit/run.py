"""One command, three layers, one invented person.   python run.py [--page]"""
import html, pathlib, sys
import layer1_base as base, layer2_xai as xai, layer3_words as words

def layers():
    """Everything the screen needs. The safety questions are asked first, then answered "no" so the example can go on."""
    first = base.ask(); a = base.ask(facts={r["fact"]: not r["stops_when"] for r in base.KIT["safety"]}); return {"question": base.KIT["decision"]["question"], "asked_first": first.unknown, "answer": a, "why": [s["plain"] for s in a.why], "flip": a.changes_it or "Nothing small would change it.", "trust": xai.can_we_trust_it(), "model": base.compare(), "doctor": words.for_doctor(a), "patient": words.for_patient(a)}

def show(L):
    print(f"{L['question']}\nInvented numbers. Research only.\n\n1. WORKS IT OUT"); [print("   It asks first:", q) for q in L["asked_first"]]; print("  ", words.MADE_UP + L["answer"].headline); [print(f"   {i}. {s}") for i, s in enumerate(L["answer"].next_steps, 1)]
    print("\n2. SHOWS WHY"); [print("   -", w) for w in L["why"]]; print("   What would change it:", L["flip"]); print("   Can we trust the reasons?"); [print(f"     {k}: {v}") for k, v in L["trust"].items()]; print("   Which model?", L["model"]); print("\n3. PUTS IT IN WORDS\n   Doctor: ", L["doctor"], "\n   Patient:", L["patient"])

CSS = ":root{--b:#f3f5f7;--c:#fff;--i:#13171b;--d:#5a646d;--g:#1860b4;--s:#e3eefb;--w:#fdf0d8;--a:#8f5300}@media(prefers-color-scheme:dark){:root{--b:#0a0c0f;--c:#16191d;--i:#f1f4f6;--d:#9fa9b1;--g:#7ab5f7;--s:#15293f;--w:#36270c;--a:#ffc56b}}*{box-sizing:border-box}body{margin:0;background:var(--b);color:var(--i);font:17px/1.5 -apple-system,system-ui,'Segoe UI',sans-serif}main{max-width:1180px;margin:0 auto;padding:48px 24px}h1{font-size:clamp(28px,4vw,50px);line-height:1.06;letter-spacing:-.04em;margin:14px 0 30px;text-wrap:balance}h2{font-size:19px;margin:0 0 14px;display:flex;gap:10px;align-items:center}h2 i{font-style:normal;width:28px;height:28px;border-radius:50%;background:var(--g);color:var(--c);display:grid;place-items:center;font-size:15px}.g{display:grid;grid-template-columns:repeat(auto-fit,minmax(300px,1fr));gap:14px}section{background:var(--c);border-radius:24px;padding:26px}.big{font-size:27px;letter-spacing:-.03em;line-height:1.12;font-weight:680;margin:0 0 14px}em{font-style:normal;background:var(--w);color:var(--a);border-radius:20px;padding:4px 12px;font-size:14px;font-weight:600}.d{color:var(--d);font-size:15px}ul,ol{padding-left:20px;margin:0 0 14px}li{margin:6px 0}.q{background:var(--w);border-radius:14px;padding:12px 16px;margin:0 0 14px}.p{background:var(--s);border-radius:20px 20px 20px 5px;padding:16px 18px;margin:0 0 14px}"

def page(L):
    e = html.escape; li = lambda x: "".join(f"<li>{e(str(s))}</li>" for s in x); a = L["answer"]
    return f"""<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{e(L['question'])}</title><style>{CSS}</style><main><em>Invented numbers. Research only</em><h1>{e(L['question'])}</h1><div class="g">
<section><h2><i>1</i>Works it out</h2>{''.join(f'<p class="q">It asks first: {e(q)}</p>' for q in L['asked_first'])}<p class="big"><small class="d">{e(words.MADE_UP)}</small><br>{e(a.headline)}</p><ol>{li(a.next_steps)}</ol><p class="d">{e(L['model'])}</p></section>
<section><h2><i>2</i>Shows why</h2><ul>{li(L['why'])}</ul><p><b>What would change it:</b> {e(L['flip'])}</p><p class="d">Can we trust the reasons?</p><ul class="d">{li(f'{k}: {v}' for k, v in L['trust'].items())}</ul></section>
<section><h2><i>3</i>Puts it in words</h2><p class="d">For the patient</p><p class="p">{e(L['patient'])}</p><p class="d">For the doctor</p><p class="p">{e(L['doctor'])}</p></section></div></main></html>"""

if __name__ == "__main__":
    L = layers(); show(L)
    if "--page" in sys.argv: f = pathlib.Path(__file__).with_name("page.html"); f.write_text(page(L), encoding="utf-8"); print(f"\nPage: {f}")
