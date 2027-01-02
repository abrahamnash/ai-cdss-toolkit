/* The screen every prototype shares: a list or a chart as a hospital record shows it, and the tool beside it.
   It knows nothing about medicine. Everything clinical comes from the demo's own demo.json and logic.js. */
const T = Tool(DATA, Engines, Logic), D = DATA, P = D.patients, S = { id: D.start || null, f: {}, done: {}, log: {}, tab: 'sum', voice: null, open: null }
const $ = s => document.querySelector(s), esc = s => String(s ?? '').replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' })[c])
const up = s => s ? s[0].toUpperCase() + s.slice(1) : s, who = id => P.find(p => p.id === id), def = n => D.facts[n], call = p => `${p.last}, ${p.first}`
const fresh = p => Object.fromEntries(T.defs.map(d => [d.name, p.facts[d.name] ?? null])); P.forEach(p => S.f[p.id] = fresh(p))
const look = p => T.run(S.f[p.id], p), fmt = v => typeof v === 'number' ? (Math.abs(v) >= 1000 ? v.toLocaleString('en-US') : String(+v.toFixed(2))) : v
const val = (n, v) => v == null ? 'Not known' : def(n).type === 'yes' ? (v ? 'Yes' : 'No') : fmt(v)
const flag = (v, lo, hi) => v == null || v === '' || typeof v !== 'number' ? '' : hi != null && v > hi ? '<span class="hl">H</span>' : lo != null && v < lo ? '<span class="hl">L</span>' : ''
const alt = (v, unit, name) => { const x = Engines.si(v, unit, name); return x ? ` (${fmt(x[0])} ${x[1]})` : '' }                       // the same value in SI units, in brackets
const MARK = { acts: '<svg viewBox="0 0 12 12" aria-hidden="true"><path class="mA" d="M0 0h12v12H0z"/></svg>AI acts, you check', recommends: '<svg viewBox="0 0 12 12" aria-hidden="true"><circle class="mB" cx="6" cy="6" r="6"/></svg>AI recommends, you decide', informs: '<svg viewBox="0 0 12 12" aria-hidden="true"><path class="mC" d="M6 0l6 12H0z"/></svg>AI informs, you decide' }

/* ---------- small pictures, in ink and grey ---------- */
const wide = () => innerWidth < 921 ? Math.max(280, innerWidth - 54) : Math.min(768, innerWidth - 510)          // drawn at true size, so the type never shrinks
const Pic = {
  line(s, W = wide(), H = 168) {
    const ys = [...s.y.filter(v => v != null), ...(s.lines || []).map(l => l.at), ...(s.band || [])], a = Math.min(...ys), b = Math.max(...ys), pad = (b - a || 1) * .16, lo = a - pad, hi = b + pad, n = s.y.length
    const L = 14, R = s.lines ? (W < 500 ? 84 : 168) : 40, x = i => L + i * (W - L - R) / (n - 1 || 1), y = v => 10 + (hi - v) / (hi - lo) * (H - 44), pts = s.y.map((v, i) => v == null ? null : [x(i), y(v), v]).filter(Boolean)
    return `<svg viewBox="0 0 ${W} ${H}" role="img" aria-label="${esc(s.title)}: ${pts.map(p => p[2]).join(', ')}">${s.band ? `<rect x="0" y="${y(s.band[1])}" width="${W - R + 14}" height="${y(s.band[0]) - y(s.band[1])}" fill="var(--panel)"/>` : ''}${(s.lines || []).map(l => `<path d="M0 ${y(l.at)}H${W - R + 14}" stroke="${l.on ? 'var(--ink)' : 'var(--soft)'}" stroke-width="${l.on ? 2 : 1.2}" stroke-dasharray="${l.on ? '' : '5 5'}"/><text class="${l.on ? 'k' : ''}" x="${W - R + 22}" y="${y(l.at) + 5}">${esc(W < 500 && l.small || l.label)}</text>`).join('')}<path d="M${pts.map(p => p[0] + ' ' + p[1]).join('L')}" fill="none" stroke="var(--ink)" stroke-width="2.5" stroke-linejoin="round"/>${pts.map((p, i) => `<circle cx="${p[0]}" cy="${p[1]}" r="${i === pts.length - 1 ? 6 : 4}" fill="var(--ink)" stroke="var(--bg)" stroke-width="2"/><text class="${i === pts.length - 1 ? 'k' : ''}" x="${p[0]}" y="${p[1] - 12}" text-anchor="${i ? 'middle' : 'start'}">${fmt(p[2])}</text>`).join('')}${s.x.map((t, i) => t && (W > 500 || n < 5 || i === 0 || i === n - 1 || i === n >> 1) ? `<text x="${x(i)}" y="${H - 6}" text-anchor="${i ? 'middle' : 'start'}">${esc(t)}</text>` : '').join('')}</svg>`
  },
  /* marks: [{at, label, kind: 'full' | 'open' | 'cross'}] on a line from..to. spans: [{from, to, label}] */
  time(s, W = wide(), H = 112) {
    const x = t => 12 + (t - s.from) / (s.to - s.from) * (W - 24), Y = 56, side = t => x(t) < 90 ? 'start' : x(t) > W - 90 ? 'end' : 'middle', X = t => side(t) === 'start' ? x(t) - 7 : side(t) === 'end' ? x(t) + 7 : x(t)
    return `<svg viewBox="0 0 ${W} ${H}" role="img" aria-label="${esc(s.title)}: ${esc(s.marks.map(m => m.label).join('; '))}"><path d="M12 ${Y}H${W - 12}" stroke="var(--soft)" stroke-width="1.5"/>${(s.spans || []).map(q => `<path d="M${x(q.from)} ${Y}H${x(q.to)}" stroke="var(--ink)" stroke-width="7"/><text class="k" x="${Math.min((x(q.from) + x(q.to)) / 2, W - 2 - q.label.length * 3.9)}" y="${Y - 16}" text-anchor="middle">${esc(q.label)}</text>`).join('')}${s.marks.map(m => `${m.kind === 'cross' ? `<path d="M${x(m.at) - 6} ${Y - 6}l12 12m0-12l-12 12" stroke="var(--ink)" stroke-width="2.5"/>` : `<circle cx="${x(m.at)}" cy="${Y}" r="7" fill="${m.kind === 'open' ? 'var(--bg)' : 'var(--ink)'}" stroke="var(--ink)" stroke-width="2"/>`}${m.label ? `<text class="${m.key ? 'k' : ''}" x="${X(m.at)}" y="${m.up ? Y - 16 : Y + 27}" text-anchor="${side(m.at)}">${esc(m.label)}</text>` : ''}${m.sub ? `<text x="${X(m.at)}" y="${m.up ? Y - 34 : Y + 46}" text-anchor="${side(m.at)}">${esc(m.sub)}</text>` : ''}`).join('')}</svg>`
  },
  bars(s, W = wide()) {
    const H = s.rows.length * 52, top = s.top || 100
    return `<svg viewBox="0 0 ${W} ${H}" role="img" aria-label="${esc(s.title)}: ${esc(s.rows.map(r => r.name + ' ' + r.v).join('; '))}">${s.rows.map((r, i) => { const y = i * 52, w = v => v / top * (W - 70); return `<text class="${r.on ? 'k' : ''}" x="0" y="${y + 15}">${esc(r.name)}</text><rect x="0" y="${y + 24}" width="${W - 70}" height="10" fill="var(--panel)"/><rect x="0" y="${y + 24}" width="${w(r.v)}" height="10" fill="${r.on ? 'var(--ink)' : 'var(--soft)'}"/><text class="${r.on ? 'k' : ''}" x="${W}" y="${y + 34}" text-anchor="end">${esc(r.text ?? r.v)}</text>` }).join('')}</svg>`
  },
  boxes(s) { return `<div class="bx">${s.rows.map(r => `<div><b>${esc(r.name)}</b><div class="r">${r.items.map(i => `<i class="${i.on == null ? 'un' : i.on ? 'on' : ''}">${esc(i.t)}${i.on == null ? '?' : ''}</i>`).join('')}</div></div>`).join('')}</div>` },
  spark(v, W = 92, H = 30) { const k = v.filter(x => x != null), a = Math.min(...k, 0), b = Math.max(...k, 8), pt = v.map((y, i) => y == null ? null : [4 + i * (W - 10) / (v.length - 1), 4 + (b - y) / (b - a || 1) * (H - 8)]).filter(Boolean); return `<svg width="${W}" height="${H}" viewBox="0 0 ${W} ${H}" role="img" aria-label="${v.join(', ')}"><path d="M${pt.map(p => p.join(' ')).join('L')}" fill="none" stroke="var(--ink)" stroke-width="1.8"/><circle cx="${pt.at(-1)[0]}" cy="${pt.at(-1)[1]}" r="3.5" fill="var(--ink)"/></svg>` }
}
const draw = s => s ? `<figure class="pic"><figcaption>${esc(s.title)}</figcaption>${Pic[s.type](s)}${s.note ? `<p>${esc(s.note)}</p>` : ''}</figure>` : ''

/* ---------- top ---------- */
const head = () => `<header class="top"><div><h1>${D.question}</h1><p><b>${D.where}, ${D.when}.</b> ${D.moment} <span class="dim">The people, the numbers and the hospital are made up.</span></p></div><nav class="who" aria-label="Patients">${D.list ? S.id ? `<button type="button" data-id="">‹ ${D.list}</button>` : `<span class="lv">${MARK[D.level]}</span>` : ''}${P.length < 5 || !D.list ? P.map(p => `<button type="button" data-id="${p.id}" aria-pressed="${S.id === p.id}">${p.last}, ${p.age}</button>`).join('') : ''}</nav></header>`

/* ---------- the list ---------- */
const chip = (p, r) => S.done[p.id] ? `<span class="cp c">Done</span> ${esc(D.options[S.done[p.id].key].name)}` : `<span class="cp ${{ now: 'a', wait: 'c', ask: 'q0' }[r.tone] || ''}">${esc(r.chip)}</span> ${esc(r.short)}`
const rows = () => P.map(p => ({ p, f: S.f[p.id], r: look(p) })).sort((a, b) => b.r.rank - a.r.rank)
function list() {
  const Q = rows(), a = T.all(Q)
  return `<section class="lead1" aria-live="polite" id="ans"><div><h2>${esc(a.head)}</h2><p>${esc(a.say)}</p></div><button type="button" class="btn two" style="width:auto;color:inherit;border-color:currentColor" data-id="${a.open}">Open ${esc(who(a.open).last)}’s ${D.page || 'chart'}</button></section>
  <section class="pan lst"><table class="lt"><thead><tr>${D.columns.map(c => `<th>${esc(c)}</th>`).join('')}<th>${esc(D.name)}</th></tr></thead><tbody>${Q.map(({ p, f, r }) => `<tr data-id="${p.id}">${T.row(f, p, r).map((c, i) => `<td${i ? ` data-h="${esc(D.columns[i])}"` : ''}>${i ? '' : `<button type="button" class="nm" data-id="${p.id}">`}${Array.isArray(c) ? (Array.isArray(c[0]) ? Pic.spark(c[0]) : esc(c[0])) : esc(c)}${i ? '' : '</button>'}${Array.isArray(c) && c[1] ? `<small> ${esc(c[1])}</small>` : ''}</td>`).join('')}<td>${chip(p, r)}</td></tr>`).join('')}</tbody></table></section><section class="pan" style="padding:4px 18px 16px">${basis(true)}</section>`
}

/* ---------- the chart ---------- */
function banner(p) {
  const f = S.f[p.id], none = /^None/.test(p.allergies), v = Object.keys(D.facts).filter(n => def(n).vital && f[n] !== undefined)
  return `<section class="pan ban" aria-label="Patient banner"><div class="n"><h2>${call(p)}</h2><span>${p.age} y, ${p.sex === 'F' ? 'female' : 'male'}</span><span><small>Born</small> ${p.born}</span><span><small>Record no.</small> ${p.mrn}</span><span>${p.bed}</span></div>
  <dl><div class="${none ? '' : 'al'}"><dt>Allergies</dt><dd>${esc(p.allergies)}</dd></div><div><dt>Code status</dt><dd>${esc(p.code)}</dd></div>${(p.top || []).map(([a, b]) => `<div><dt>${esc(a)}</dt><dd>${esc(b)}</dd></div>`).join('')}${v.map(n => `<div><dt>${def(n).vital}</dt><dd>${f[n] == null ? 'Not taken' : fmt(f[n]) + (def(n).pair ? '/' + fmt(f[def(n).pair]) : '')} <u>${def(n).unit || ''}${def(n).pair ? '' : esc(alt(f[n], def(n).unit, def(n).label))}</u>${flag(f[n], def(n).low, def(n).high)}</dd></div>`).join('')}${p.taken ? `<div><dt>Taken</dt><dd>${p.taken}</dd></div>` : ''}</dl></section>`
}
function control(p, d) {
  const v = S.f[p.id][d.name], id = 'c-' + d.name.replace(/\W/g, '')
  if (d.type === 'number') return `<div><label for="${id}">${esc(d.label)} <b>${v == null ? 'Not known' : fmt(v) + (d.unit ? ' ' + d.unit : '') + alt(v, d.unit, d.label)}</b></label><input type="range" id="${id}" data-f="${esc(d.name)}" min="${d.min}" max="${d.max}" step="${d.step}" value="${v ?? d.min}"></div>`
  const o = [...(d.type === 'yes' ? [[1, 'Yes'], [0, 'No']] : d.values.map(x => [x, x])), ...(d.ask ? [[null, 'Not known']] : [])]
  if (o.length > 3) return `<div><label for="${id}">${esc(d.label)}</label><select id="${id}" data-pick="${esc(d.name)}">${o.map(([x, t]) => `<option value="${esc(JSON.stringify(x))}" ${v === x ? 'selected' : ''}>${esc(t)}</option>`).join('')}</select></div>`
  return `<div><div class="l" id="${id}">${esc(d.label)}</div><div class="seg" role="group" aria-labelledby="${id}">${o.map(([x, t]) => `<button type="button" data-f="${esc(d.name)}" data-v="${esc(JSON.stringify(x))}" aria-pressed="${v === x}">${esc(t)}</button>`).join('')}</div></div>`
}
const whatif = p => `<section class="pan if" aria-label="Change a fact"><div class="h"><h3>Change a fact, and watch the answer</h3><button type="button" class="lk" data-a="reset" ${JSON.stringify(S.f[p.id]) === JSON.stringify(fresh(p)) ? 'disabled' : ''}>Put back</button></div><div class="ctl">${T.defs.filter(d => d.slider && !(p.hide || []).includes(d.name)).map(d => control(p, d)).join('')}</div></section>`
function table(p) {
  if (!p.results) return ''
  const t = p.times, n = t.length - 1, f = S.f[p.id], now = r => r.fact ? f[r.fact] : r.v[n]
  return `<h3>${p.results_title || 'Results'}</h3><div class="sc"><table class="rt"><thead><tr><th class="t">Test</th><th class="nw">${esc(t[n])}</th><th style="text-align:left">Unit</th><th style="text-align:left">Range</th>${t.slice(0, n).reverse().map(x => `<th>${esc(x)}</th>`).join('')}</tr></thead><tbody>${p.results.map(r => `<tr><td class="t">${esc(r.test)}</td><td class="nw">${now(r) == null ? 'Not sent' : fmt(now(r))}${flag(now(r), r.low, r.high)}</td><td class="l">${esc(r.unit)}<span class="dim">${esc(alt(now(r), r.unit, r.test))}</span></td><td class="l">${r.low != null && r.high != null ? `${r.low} to ${r.high}` : r.high != null ? `${r.high} or less` : r.low != null ? `${r.low} or more` : ''}</td>${r.v.slice(0, n).reverse().map(x => `<td class="dim">${x == null ? '' : fmt(x)}${flag(x, r.low, r.high)}</td>`).join('')}</tr>`).join('')}</tbody></table></div>`
}
const report = (x, quotes = []) => { let t = esc(x.text); for (const q of quotes) t = t.replace(esc(q), m => `<mark>${m}</mark>`); return `<div class="rep"><b>${esc(x.title)}</b> <span class="dim">${esc(x.when)}${x.by ? ', ' + esc(x.by) : ''}</span><br>${t}</div>` }
const TABS = {
  sum: ['Summary', (p, r) => `${draw(r.pic)}${p.letter ? `<h3>${esc(p.letter.title)}</h3>${report({ ...p.letter, title: p.letter.from }, r.quotes)}` : ''}<div class="two"><section><h3>Problems</h3><ol>${p.problems.map(x => `<li>${esc(x)}</li>`).join('')}</ol></section><section><h3>Medicines</h3><ul>${p.meds.map(m => `<li>${esc(m[0])} <span class="dim">${esc(m[1])}</span></li>`).join('')}</ul></section></div>${table(p)}${(p.reports || []).length ? `<h3>Reports</h3>${p.reports.map(x => report(x, r.quotes)).join('')}` : ''}`],
  note: ['Notes', (p, r) => [...(S.log[p.id] || []).slice().reverse().map(x => ({ title: 'Draft note, for you to sign', when: D.when, text: x })), ...p.notes].map(x => report(x, r.quotes)).join('')]
}
const chart = (p, r) => `<section class="pan ch" aria-label="Chart"><div class="tabs" role="tablist">${Object.entries(TABS).filter(([k]) => k !== 'note' || p.notes.length || (S.log[p.id] || []).length).map(([k, [t]]) => `<button type="button" role="tab" data-t="${k}" aria-selected="${S.tab === k}">${t}${k === 'note' ? ` (${p.notes.length + (S.log[p.id] || []).length})` : ''}</button>`).join('')}</div><div class="bd" role="tabpanel">${TABS[S.tab][1](p, r)}</div></section>`

/* ---------- the tool, in its three layers ---------- */
const layer = (n, t, h) => `<section class="ly"><h3><i>${n}</i>${t}</h3>${h}</section>`
const then = (p, r, k) => (typeof r.next[k] === 'function' ? r.next[k]() : r.next[k]) || []
function options(r) {
  return `<div class="opts">${Object.entries(D.options).map(([k, o]) => { const x = r.options[k], best = k === r.key; return `<details class="op" data-k="${k}" ${(S.open === null ? best : S.open === k) ? 'open' : ''}><summary>${esc(o.name)}${r.off[k] ? '<em class="no">Ruled out</em>' : best ? `<em>${D.level === 'informs' ? 'Points here' : 'Suggested'}</em>` : ''}</summary><dl>${r.off[k] ? `<dt>Rule</dt><dd>${esc(r.off[k])}</dd>` : ''}<dt>For</dt>${x.for.map(t => `<dd>${esc(t)}</dd>`).join('')}<dt>Against</dt>${x.against.map(t => `<dd>${esc(t)}</dd>`).join('')}</dl><button type="button" class="btn pick ${best ? '' : 'two'}" data-a="choose" data-k="${k}">${esc(o.button)}</button></details>` }).join('')}</div>`
}
function done(p, r) {
  const d = S.done[p.id], o = D.options[d.key], moved = r.key !== d.said
  return `${moved ? `<div class="warn"><b>Something changed since you chose.</b> The tool now says: ${esc(r.head)} Undo to look again.</div>` : ''}<div class="fin" id="ans"><h2>You chose: ${esc(o.name)}</h2><p class="dim">${d.key === d.said ? 'This matches the tool.' : 'The tool said something else. Your choice stands.'}</p>${d.key !== d.said ? `<div class="rs" role="group" aria-label="Why?">${D.reasons.map(x => `<button type="button" data-a="because" data-v="${esc(x)}" aria-pressed="${d.why === x}">${esc(x)}</button>`).join('')}</div>` : ''}<h4>What happens next</h4><ol class="nx">${d.next.map(([what, who], i) => `<li><i>${i + 1}</i><span>${esc(what)} <span class="dim">${esc(who)}</span></span></li>`).join('')}</ol><div class="acts"><button type="button" class="btn two" data-a="undo">Undo</button>${D.list ? '<button type="button" class="btn" data-id="">Back to the list</button>' : ''}</div></div>`
}
function tool(p, r) {
  const f = S.f[p.id], V = Object.keys(r.words), v = V.includes(S.voice) ? S.voice : V[0], F = T.flips(f, p).slice(0, 4)
  const answer = m => { const d = def(m.fact), b = (v, t) => `<button type="button" data-f="${esc(m.fact)}" data-v="${esc(JSON.stringify(v))}">${esc(t)}</button>`, back = p.would?.[m.fact] ?? d.usual; return d.type === 'yes' ? b(1, 'Yes') + b(0, 'No') : d.type === 'pick' ? d.values.map(x => b(x, x)).join('') : back != null ? b(back, `Show a result: ${fmt(back)}${d.unit ? ' ' + d.unit : ''}`) : '' }
  const ask = r.missing.length ? `<div class="q"><h4>Missing. Ask first</h4>${r.missing.map(m => `<div class="m"><div>${esc(m.ask)} <span class="dim">Ask ${esc(m.who)}.</span></div><div class="acts">${answer(m)}</div></div>`).join('')}</div>` : ''
  return `<aside class="pan tool" aria-label="${esc(D.name)}"><div class="by"><b>${esc(D.name)}</b><span>${MARK[D.level]}</span></div>
  ${layer(1, 'Works it out', S.done[p.id] ? done(p, r) : `<div class="ans ${r.tone === 'ask' ? 'ask' : ''}" id="ans" aria-live="polite"><h2>${esc(r.head)}</h2><p>${esc(r.say)}</p></div>${ask}${options(r)}`)}
  ${layer(2, 'Shows why', `<ul class="ck">${r.checks.map(([n, s, t]) => `<li><i class="${s === 'hot' ? 'hot' : s === 'ask' ? 'un' : ''}" role="img" aria-label="${{ hot: 'Counts', ask: 'Not known', ok: 'Fine' }[s]}">${{ hot: '!', ask: '?', ok: '✓' }[s]}</i><span><b>${esc(n)}</b> ${esc(t)}</span></li>`).join('')}</ul>${F.length ? `<h4>What would change it</h4><div class="fl">${F.map(x => { const d = def(x.fact); return `<button type="button" data-f="${esc(x.fact)}" data-v="${esc(JSON.stringify(x.to))}">If ${esc(d.says ? d.says[d.type === 'yes' ? (x.to ? 0 : 1) : 0].replace('{}', (d.type === 'pick' ? val(x.fact, x.to).toLowerCase() : val(x.fact, x.to)) + (d.unit ? ' ' + d.unit : '')) : `${d.label.toLowerCase()} were ${val(x.fact, x.to)}`)}: <b>${esc(D.options[x.then].name.toLowerCase())}</b></button>` }).join('')}</div>` : '<h4>What would change it</h4><p class="dim">No single fact above would. It would take two.</p>'}<div class="src"><h4>What it leans on</h4>${D.sources.map(s => `<a href="${s.url}">${esc(s.name)}</a>`).join('')}</div>`)}
  ${layer(3, 'Puts it in words', `<div class="vo" role="group" aria-label="Who is it for?">${V.map(k => `<button type="button" data-w="${k}" aria-pressed="${k === v}">${k}</button>`).join('')}</div><p class="say">${esc(r.words[v])}</p><p class="dim" style="font-size:15px">Fixed sentences, filled in from the facts. No language model runs in this demo.</p>`)}${basis(false)}</aside>`
}

/* Where the rules come from, who the tool is not for, and a word on units. On every screen, so that nobody has to take a threshold on trust. */
const basis = links => `<section class="ly src" aria-label="Limits">${links ? `<h3>What it leans on</h3>${D.sources.map(s => `<a href="${esc(s.url)}" rel="noopener">${esc(s.name)}</a>`).join('')}` : ''}<h4>Not for</h4><p>${esc(D.not_for)}</p><p class="dim" style="font-size:15px">Results are in the units of this made-up record, with SI units in brackets. A hospital sets its own units, ranges and thresholds before any use.</p></section>`

/* ---------- putting it together ---------- */
function show() {
  const a = document.activeElement, keep = a && a.dataset && (a.dataset.f && a.dataset.v || a.id) ? (a.id ? '#' + a.id : `[data-f="${a.dataset.f}"][data-v='${a.dataset.v}']`) : null, p = who(S.id), r = p && look(p)
  $('#app').innerHTML = head() + (p ? `<div class="cg"><div class="left">${banner(p)}${whatif(p)}${chart(p, r)}</div>${tool(p, r)}</div>` : list())
  if (keep) { const b = $(keep); if (b) b.focus({ preventScroll: true }) }
  $('#mini').textContent = p ? (S.done[p.id] ? 'You chose: ' + D.options[S.done[p.id].key].name : r.head) : ''; watch()
}
let eye; function watch() { eye && eye.disconnect(); const a = $('#ans'); if (!S.id || !a || !window.IntersectionObserver) return $('#mini').classList.add('away'); eye = new IntersectionObserver(e => $('#mini').classList.toggle('away', e[0].isIntersecting)); eye.observe(a) }
const set = (n, v) => { S.f[S.id][n] = v; S.open = null; show() }
document.addEventListener('click', e => {
  const b = e.target.closest('[data-id],[data-f][data-v],[data-t],[data-w],[data-a]'); if (!b || b.disabled) return
  const d = b.dataset, p = who(S.id)
  if (d.id !== undefined) { S.id = d.id || null; S.tab = 'sum'; S.open = null; show(); scrollTo(0, 0) }
  else if (d.f) set(d.f, JSON.parse(d.v))
  else if (d.t) { S.tab = d.t; show() }
  else if (d.w) { S.voice = d.w; show() }
  else if (d.a === 'reset') { S.f[S.id] = fresh(p); S.open = null; show() }
  else if (d.a === 'choose') { const r = look(p); S.done[p.id] = { key: d.k, said: r.key, next: then(p, r, d.k) }; (S.log[p.id] ||= []).push(`${D.name}: ${r.head} ${r.say} Chosen: ${D.options[d.k].name}. ${r.checks.filter(c => c[1] !== 'ok').map(c => c[0] + ' ' + c[2]).join(' ')}`); S.open = null; show(); if (innerWidth < 921) $('.tool').scrollIntoView() }
  else if (d.a === 'because') { S.done[p.id].why = d.v; show() }
  else if (d.a === 'undo') { S.tab = 'sum'; delete S.done[p.id]; S.log[p.id].pop(); S.open = null; show() }
})
document.addEventListener('change', e => { if (e.target.dataset.pick) set(e.target.dataset.pick, JSON.parse(e.target.value)) })
document.addEventListener('toggle', e => { if (e.target.matches?.('.op') && e.target.open) document.querySelectorAll('.op[open]').forEach(o => { if (o !== e.target) o.open = false }) }, true)
/* While a slider moves, everything is drawn again except the sliders, so the hand never loses its grip. */
document.addEventListener('input', e => {
  const n = e.target.dataset.f; if (!n) return
  S.f[S.id][n] = +e.target.value; S.open = null; const p = who(S.id), r = look(p), b = e.target.parentElement.querySelector('b')
  b.textContent = fmt(S.f[p.id][n]) + (def(n).unit ? ' ' + def(n).unit : '') + alt(S.f[p.id][n], def(n).unit, def(n).label); $('.if .lk').disabled = false
  $('.ban').outerHTML = banner(p); $('.ch').outerHTML = chart(p, r); $('.tool').outerHTML = tool(p, r); $('#mini').textContent = S.done[p.id] ? 'You chose: ' + D.options[S.done[p.id].key].name : r.head; watch()
})
const from = new URLSearchParams(location.search).get('p'); if (from && who(from)) S.id = from
let wasWide = innerWidth; addEventListener('resize', () => { if (innerWidth !== wasWide) { wasWide = innerWidth; show() } })
show()
