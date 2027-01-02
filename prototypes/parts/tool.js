/* What every prototype does the same way: apply the safety rules, run the demo's own logic, list what is missing, and check the words.
   A demo adds two things: demo.json (the made-up people and the facts) and logic.js (the rules for its one decision). */
const Tool = (D, E, makeLogic) => {
  const L = makeLogic(E, D), defs = Object.entries(D.facts).map(([name, d]) => ({ name, ...d }))
  const numbers = s => (String(s).match(/\d+(?:,\d{3})*(?:\.\d+)?/g) || []).map(x => +x.replace(/,/g, ''))

  function run(f, p) {
    const off = {}
    for (const r of E.rules(D.never_if, f)) for (const o of [].concat(r.never)) off[o] = r.because
    const r = L.decide(f, p, off)
    if (off[r.key]) { r.key = D.fall_back.find(o => !off[o]); r.head = D.options[r.key].name + '.'; r.say = `A safety rule decides this: ${Object.values(off)[0]}` }
    r.off = off
    r.missing = defs.filter(d => d.ask && f[d.name] == null && !(r.settled || []).includes(d.name)).map(d => ({ fact: d.name, ask: d.ask, who: d.who }))
    /* The third layer may only repeat numbers that are in the record or in the working. Anything else is thrown out. */
    const known = new Set([f, p, r.checks, r.say, r.head, r.working || '', r.options].flatMap(x => numbers(JSON.stringify(x))))
    for (const k in r.words) if (numbers(r.words[k]).some(n => !known.has(n))) r.words[k] = `${r.head} ${r.say}`
    return r
  }
  const key = p => f => run(f, p).key
  const flips = (f, p) => E.flips(key(p), f, defs.filter(d => d.move))
  return { run, flips, defs, row: L.row, all: L.all, numbers }
}
if (typeof module !== 'undefined') module.exports = Tool
