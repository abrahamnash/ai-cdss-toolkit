"""The card a doctor sees, as one still web page with nothing to install.

    a small table of whole numbers out of the same 100 people, with "29 fewer" or "4 more" beside each, so the trade-off reads as a sentence
    only the options still open, one row for each thing that can happen, harms beside benefits          one number on the front, its range one tap behind
    never a bare number: always options, what would change it, and a next step                         the doctor says what they would do first, and that answer is locked

Pictures of 100 dots were tried and dropped on 1 January 2027: the first doctor to see them didn't find them clear. The trials behind them were in patients and the public, not doctors.
"""
import html, json
from ..layer3_words import WORDS, cap

E = lambda t: html.escape(str(t))
CSS = """:root{--page:#f9f9f9;--card:#fff;--ink:#191919;--soft:#5f5f5f;--line:#e0e0e0;--c1:#257de0;--care:#fff6e0}
@media(prefers-color-scheme:dark){:root{--page:#0b0b0b;--card:#191919;--ink:#efefef;--soft:#a6a6a6;--line:#333;--c1:#338ced;--care:#2c2613}}
*{box-sizing:border-box}body{margin:0;background:var(--page);color:var(--ink);font:16px/1.5 system-ui,-apple-system,"Segoe UI",Roboto,sans-serif}main{max-width:880px;margin:0 auto;padding:24px 16px 56px}
h1{font-size:1.05rem;margin:0}h2{font-size:1.5rem;line-height:1.25;margin:0 0 4px;text-wrap:balance}h3{font-size:1rem;margin:24px 0 6px}p,ul,ol{margin:6px 0}ul,ol{padding-left:22px}li{margin:4px 0}.soft{color:var(--soft)}.small{font-size:.875rem}
.card{background:var(--card);border:1px solid var(--line);border-radius:12px;padding:20px;margin-top:16px}.tag{border:1px solid var(--line);border-radius:99px;padding:2px 10px;font-size:.8125rem;color:var(--soft);white-space:nowrap}.top{display:flex;gap:12px;justify-content:space-between;align-items:center;flex-wrap:wrap}
.facts{display:flex;flex-wrap:wrap;gap:6px 20px;margin:8px 0 0}.facts b{font-variant-numeric:tabular-nums}button{font:inherit;color:inherit;background:var(--card);border:1px solid var(--soft);border-radius:8px;padding:9px 14px;min-height:44px;cursor:pointer}button:hover{border-color:var(--ink)}button:focus-visible,summary:focus-visible{outline:3px solid var(--c1);outline-offset:2px}[data-answer]:focus{outline:none}button:disabled{cursor:default;opacity:.75}button[aria-pressed=true]:disabled{opacity:1}button[aria-pressed=true]{background:var(--ink);color:var(--card)}.row{display:flex;flex-wrap:wrap;gap:8px;margin-top:10px}
table{width:100%;border-collapse:collapse;margin-top:14px;table-layout:fixed}th,td{text-align:left;vertical-align:top;padding:12px 8px;border-top:1px solid var(--line)}thead th{border:0;padding-bottom:6px}tbody th{font-weight:600;width:24%}caption{text-align:left;padding-bottom:8px;font-weight:600}.n{font-size:1.5rem;font-weight:650;font-variant-numeric:tabular-nums;margin-right:8px}
.care{background:var(--care);border-radius:8px;padding:10px 14px;margin-top:20px}summary{cursor:pointer;padding:6px 0;min-height:32px}[hidden]{display:none!important}.range{display:none}.ranges .range{display:block}
@media(max-width:560px){table,caption,thead,tbody,tr,td,tbody th{display:block;width:100%}thead{display:none}td{border:0;padding:4px 0;display:flex;flex-wrap:wrap;gap:0 8px;align-items:baseline}td::before{content:attr(data-o);flex:1 1 9rem}td .range{flex-basis:100%}tbody th{padding:14px 0 4px}}"""


num = lambda p: "0" if p == 0 else "fewer than 1" if p < .005 else "more than 99" if p > .995 else f"{100 * p:.0f}"

def against(a, b):
    """The difference between the two whole numbers on the card, so the reader's own subtraction always agrees."""
    d = round(100 * b[0]) - round(100 * a[0]); return "no change" if not d else f"{abs(d)} {'more' if d > 0 else 'fewer'}"

def spread(v): a, b = num(v[1]), num(v[2]); return "" if a == b else f'<span class="range small soft">could be {a} to {b}</span>'

def body(kit, a, x, who="", i=0):
    """One person's card. a: the Answer from kit(x, ...)."""
    s, N = kit.spec, a.numbers; val = lambda f, v: "not known" if v is None or v != v else str(v) if isinstance(v, str) else ("yes" if v else "no") if f["unit"] == "yes/no" and v in (0, 1) else f"{v:g} {f['unit']}"; L = []
    facts = '<div class="facts">' + "".join(f"<span>{E(cap(f['name']))} <b>{E(val(f, v))}</b></span>" for f, v in zip(s["facts"], x)) + "</div>"
    barred, said = N.get("barred", {}), N.get("answers", {}); asks = list(dict.fromkeys((q["ask"], q["fact"]) for v in s["rules"].values() for q in v))
    facts += '<div class="facts small">' + "".join(f"<span>{E(q)} <b>{'yes' if said.get(k) is True else 'no' if said.get(k) is False else 'not answered'}</b></span>" for q, k in asks) + "</div>"
    out = [f'<section class="card"><div class="top"><h1>{E(s["title"])}</h1>' + ('<span class="tag">Invented person. Not for patients</span>' if s.get("invented") else "") + f'</div>{facts}</section>']
    first = s.get("ask_doctor_first") and a.answer in ("leans_to", "close_call")
    if first: out.append(f'<section class="card first" data-first><strong>Before you look: what would you choose?</strong><div class="row">' + "".join(f'<button type="button" data-pick="{E(o)}"{" disabled data-barred" if o in barred else ""}>{E(cap(o))}{" (ruled out)" if o in barred else ""}</button>' for o in kit.options + ["I'm not sure"]) + "</div></section>")
    L.append(f"<h2>{E(a.headline)}</h2>")
    if first: L.append('<p class="soft" data-yours role="status"></p>')
    if a.unknown: L.append("<ul>" + "".join(f"<li>{E(u)}</li>" for u in a.unknown) + "</ul>")
    if "chances" in N and a.answer != "need_facts":
        open_ = [o for o in kit.options if o not in N["barred"]]; L.append(f'<table><caption>Out of 100 people like this, how many will have this within {kit.when:g} {E(s["per"])}?</caption><thead><tr><th></th>' + "".join(f'<th scope="col">{E(cap(o))}</th>' for o in open_) + "</tr></thead><tbody>")
        for h in [kit.main] + kit.harms:
            L.append(f'<tr><th scope="row">{E(cap(h))}</th>' + "".join(f'<td data-o="{E(cap(o))}"><span class="n">{num(N["chances"][o][h][0])}</span><span class="soft">{against(N["chances"][open_[0]][h], N["chances"][o][h]) if o != open_[0] else ""}</span>{spread(N["chances"][o][h])}</td>' for o in open_) + "</tr>")
        L.append('</tbody></table><button type="button" data-ranges aria-pressed="false">Show how sure these numbers are</button>')
    words = [w for w in a.why if w["kind"] != "chance"]
    if words: L.append(f"<h3>{'Ruled out' if a.answer in ('need_facts', 'none_safe') else 'Why'}</h3><ul>" + "".join(f"<li>{E(w['plain'])}</li>" for w in words) + "</ul>")
    if a.changes_it and a.answer != "need_facts": L.append(f"<h3>What would change this</h3><p>{E(a.changes_it)}</p>")
    L.append("<h3>Next</h3><ol>" + "".join(f"<li>{E(n)}</li>" for n in a.next_steps) + "</ol>")
    if N.get("checked") and a.answer != "need_facts": L.append(f"<h3>How it was checked</h3><p>{E(N['checked'])}</p>")
    if N.get("cautions"): L.append('<div class="care"><strong>Be careful</strong><ul>' + "".join(f"<li>{E(c)}</li>" for c in N["cautions"]) + "</ul></div>")
    if "order" in N: L.append("<details><summary>What do these words mean?</summary>" + "".join(f"<p><b>{E(cap(k))}.</b> {E(WORDS[k][0])} {E(WORDS[k][1])}</p>" for k in ("trial", "average effect", "this time span", "close call")) + "</details>")
    L.append(f'<p class="soft small">{E(s["source"]["label"])}. {E(s["source"]["trial"])}. Version {E(s["version"])}. It informs the choice. The doctor and the person make it.</p>')
    out.append(f'<section class="card" data-answer tabindex="-1" data-lean="{E(N.get("best", ""))}" data-close="{E("|".join(N.get("order", [])[:2]) if a.answer == "close_call" else "")}"{" hidden" if first else ""}>{"".join(L)}</section>'); return f'<div data-person="{i}"{" hidden" if i else ""}>{"".join(out)}</div>'

PLAIN = "[hidden]{display:block!important}nav,.first{display:none!important}"      # with scripts off, everything is shown
JS = """document.addEventListener('click',e=>{const b=e.target.closest('button');if(!b)return;const p=b.closest('[data-person]');
if(b.dataset.show!==undefined){document.querySelectorAll('[data-person]').forEach(d=>d.hidden=d.dataset.person!==b.dataset.show);document.querySelectorAll('[data-show]').forEach(x=>x.setAttribute('aria-pressed',x===b))}
if(b.dataset.pick!==undefined){const a=p.querySelector('[data-answer]'),y=b.dataset.pick,l=a.dataset.lean,c=a.dataset.close?a.dataset.close.split('|'):[];a.hidden=false;p.querySelectorAll('[data-pick]').forEach(x=>{x.setAttribute('aria-pressed',x===b);x.disabled=true});
a.querySelector('[data-yours]').textContent=y==="I'm not sure"?"You weren't sure.":'You chose '+y+(c.length?(c.includes(y)?'. The sums see little between the top two, and yours is one of them.':'. The sums put it behind '+c.join(' and ')+'.'):y===l?'. The tool leans the same way.':'. The tool leans towards '+l+'. If you still prefer yours, note why.');a.focus({preventScroll:true})}
if(b.dataset.ranges!==undefined){const on=p.classList.toggle('ranges');b.setAttribute('aria-pressed',on);b.textContent=on?'Hide how sure these numbers are':'Show how sure these numbers are'}})"""

def page(kit, people):
    """people: [(name, facts, Answer)]. One page, with a button for each person."""
    nav = "" if len(people) < 2 else '<nav class="row" aria-label="Example people">' + "".join(f'<button type="button" data-show="{i}" aria-pressed="{"true" if not i else "false"}">{E(n)}</button>' for i, (n, _, _) in enumerate(people)) + "</nav>"
    return f'<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{E(kit.spec["title"])}</title><style>{CSS}</style><noscript><style>{PLAIN}</style></noscript></head><body><main>{nav}{"".join(body(kit, a, x, n, i) for i, (n, x, a) in enumerate(people))}</main><script>{JS}</script></body></html>'
