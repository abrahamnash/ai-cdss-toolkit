/* Runs the demos without a browser, for test_prototypes.py. Reads [{demo, patient, change}] and answers with what each tool would say. */
const fs = require('fs'), path = require('path'), E = require('./engines.js'), Tool = require('./tool.js'), made = {}
const load = d => made[d] ||= (() => { const D = JSON.parse(fs.readFileSync(path.join(__dirname, '..', d, 'demo.json'))); return { D, T: Tool(D, E, require(path.join('..', d, 'logic.js'))) } })()
const ask = JSON.parse(fs.readFileSync(0))
const out = ask.map(q => {
  if (q.engine) return E[q.engine](...q.with)
  const { D, T } = load(q.demo), p = D.patients.find(x => x.id === q.patient), f = { ...Object.fromEntries(T.defs.map(d => [d.name, p.facts[d.name] ?? null])), ...q.change }, r = T.run(f, p)
  for (const k in r.next) if (typeof r.next[k] === 'function') r.next[k] = r.next[k]()
  return { ...r, ...(q.flips ? { flips: T.flips(f, p) } : {}), ...(q.list ? { list: T.all(D.patients.map(p => { const f = { ...Object.fromEntries(T.defs.map(d => [d.name, p.facts[d.name] ?? null])) }; return { p, f, r: T.run(f, p) } }).sort((a, b) => b.r.rank - a.r.rank)), row: T.row(f, p, r) } : {}) }
})
process.stdout.write(JSON.stringify(out))
