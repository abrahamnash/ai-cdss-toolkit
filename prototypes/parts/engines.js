/* The toolkit's engines, in the browser. Each one matches the Python it is named after, and test_prototypes.py compares the two on made-up cases.

   rules      scaffolds/rules.py    safety rules a clinician can read. They outrank everything else
   changed    cdss.HasItChanged     is this change bigger than chance?
   trend      cdss.GettingWorse     which way is this number heading?
   weigh      cdss.WeighItTogether  which option costs this person least, by what they mind most?
   flips      after cdss.Explainer.counterfactual: the smallest single change that gives another answer */
const Engines = {
  /* "age >= 65 and platelets < 50" as [[fact, sign, number]]. Read, never run. */
  parse(text, names) {
    return text.split(/\s+and\s+(?=.+?[<>=!])/).map(part => {
      const m = part.trim().match(/^(.+?)\s*(<=|>=|!=|<|>|=)\s*(-?\d+(?:\.\d+)?|yes|no)$/)
      if (!m) throw Error(`Can't read this rule: ${part}`)
      if (names && !names.includes(m[1].trim())) throw Error(`The rule uses '${m[1].trim()}', which isn't in the list of facts.`)
      return [m[1].trim(), m[2], m[3] === 'yes' ? 1 : m[3] === 'no' ? 0 : +m[3]]
    })
  },

  /* The rules that hold for this person. A blank fact can't set one off, so the tool asks for it. */
  rules(list, f) {
    const is = { '<=': (a, b) => a <= b, '>=': (a, b) => a >= b, '!=': (a, b) => a !== b, '<': (a, b) => a < b, '>': (a, b) => a > b, '=': (a, b) => a === b }
    return (list || []).filter(r => Engines.parse(r.if).every(([k, o, v]) => f[k] != null && is[o](+f[k], v)))
  },

  /* How far a result can move by chance alone, in percent. noise: the lab's own. swing: one healthy person's. */
  limits(noise, swing) {
    const w = 1.96 * Math.sqrt(2 * (Math.log1p((noise / 100) ** 2) + Math.log1p((swing / 100) ** 2)))
    return [-100 * Math.expm1(-w), 100 * Math.expm1(w)]
  },
  changed(before, after, noise, swing) {
    const [fall, rise] = Engines.limits(noise, swing), c = 100 * (after - before) / before
    return { percent: c, needed: c > 0 ? rise : fall, real: Math.abs(c) > (c > 0 ? rise : fall) }
  },

  /* A straight line through the readings. real: would chance alone explain this slope less than 1 time in 20? */
  trend(t, v) {
    const n = t.length, mt = t.reduce((a, b) => a + b, 0) / n, mv = v.reduce((a, b) => a + b, 0) / n
    const sxx = t.reduce((a, x) => a + (x - mt) ** 2, 0), slope = t.reduce((a, x, i) => a + (x - mt) * (v[i] - mv), 0) / sxx
    const s = Math.sqrt(v.reduce((a, y, i) => a + (y - mv - slope * (t[i] - mt)) ** 2, 0) / (n - 2))
    const T = [12.706, 4.303, 3.182, 2.776, 2.571, 2.447, 2.365, 2.306, 2.262, 2.228, 2.201, 2.179, 2.160, 2.145, 2.131, 2.120]
    return { slope, real: n > 2 && Math.abs(slope) / (Math.max(s, 1e-9) / Math.sqrt(sxx)) > (T[n - 3] || 2.1) }
  },

  /* options: name -> {harm: chance}. minds: harm -> how bad it is to this person, out of 100. */
  weigh(options, minds) {
    const burden = Object.fromEntries(Object.entries(options).map(([o, h]) => [o, Object.entries(h).reduce((a, [k, p]) => a + minds[k] * p, 0)]))
    return { burden, order: Object.keys(options).sort((a, b) => burden[a] - burden[b]) }
  },

  /* One fact at a time: what is the nearest value that gives a different answer? answer: facts -> key. defs: the facts that may move. */
  flips(answer, f, defs) {
    const now = answer(f), out = []
    for (const d of defs) {
      const was = f[d.name]; if (was == null) continue
      const tries = d.type === 'yes' ? [1 - was] : d.type === 'pick' ? d.values.filter(v => v !== was) : []
      if (d.type === 'number') for (let k = 1, n = Math.round((d.max - d.min) / d.step); k <= n; k++) for (const s of [-1, 1]) {
        const v = Engines.tidy(was + s * k * d.step, d.step); if (v >= d.min - 1e-9 && v <= d.max + 1e-9) tries.push(v)
      }
      const hit = tries.find(v => answer({ ...f, [d.name]: v }) !== now)
      if (hit !== undefined) out.push({ fact: d.name, from: was, to: hit, then: answer({ ...f, [d.name]: hit }), far: d.type === 'number' ? Math.abs(hit - was) / (d.max - d.min) : .2 })
    }
    return out.sort((a, b) => a.far - b.far)
  },
  tidy(v, step) { return +(Math.round(v / step) * step).toFixed(3) }
}
if (typeof module !== 'undefined') module.exports = Engines
