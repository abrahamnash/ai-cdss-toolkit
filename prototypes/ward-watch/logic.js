/* Ward watch: who to see now, at four in the morning?

   1. Add up the readings the way many hospitals do (NEWS2, Royal College of Physicians 2017). Seven readings, 0 to 20 points.
   2. Then ask what the number can't say: is it climbing, is it this person's usual, is the nurse worried, and is anything missing?
   So the highest number isn't always first. A missing reading is never read as a good one, and never scored.
   A score of 7 or more always means now. Steady all night and already seen changes the order on the list, never the urgency: only a senior doctor's written plan does that. */
const Logic = (E, D) => {
  const step = (v, cuts) => { for (const [top, pts] of cuts) if (v <= top) return pts }
  const ALL = Infinity
  function parts(r, low) {
    const o = r.oxygen, sat = low ? (o <= 83 ? 3 : o <= 85 ? 2 : o <= 87 ? 1 : o <= 92 || !r.on ? 0 : o <= 94 ? 1 : o <= 96 ? 2 : 3) : step(o, [[91, 3], [93, 2], [95, 1], [ALL, 0]])
    return [['Breathing', step(r.breaths, [[8, 3], [11, 1], [20, 0], [24, 2], [ALL, 3]])], ['Oxygen', sat], ['Needs oxygen', r.on ? 2 : 0], ['Pressure', step(r.pressure, [[90, 3], [100, 2], [110, 1], [219, 0], [ALL, 3]])],
      ['Heart rate', step(r.heart, [[40, 3], [50, 1], [90, 0], [110, 1], [130, 2], [ALL, 3]])], ['Newly confused or drowsy', r.drowsy ? 3 : 0], ['Temperature', step(r.temp, [[95, 3], [96.8, 1], [100.4, 0], [102.2, 1], [ALL, 2]])]]
  }
  const total = P => P.reduce((a, x) => a + x[1], 0)

  function decide(f, p, off) {
    const low = f['oxygen goal 88 to 92'] === 1, blank = ['breathing rate', 'heart rate', 'oxygen', 'systolic pressure', 'temperature'].some(k => f[k] == null)
    const now = { breaths: f['breathing rate'], oxygen: f.oxygen, on: f['on oxygen'] === 1, pressure: f['systolic pressure'], heart: f['heart rate'], drowsy: f['newly confused or drowsy'] === 1, temp: f.temperature }
    const past = p.past.map(x => total(parts({ breaths: x[0], oxygen: x[1], on: x[2], pressure: x[3], heart: x[4], drowsy: x[5], temp: x[6] }, low)))
    const P = blank ? [] : parts(now, low), n = blank ? null : total(P), rise = blank ? 0 : n - Math.min(...past.slice(-3)), worry = f['nurse is worried'] === 1, comfort = f['comfort care only'] === 1
    const steady = !blank && n >= 5 && Math.max(...past, n) - Math.min(...past, n) <= 1, seen = f['seen by a doctor at this score'] === 1, three = P.some(x => x[1] === 3)
    let key = blank ? 'measure' : comfort ? 'round' : n >= 7 || n >= 5 && rise >= 3 || worry && n >= 3 ? 'now' : n >= 5 || three || rise >= 3 && n >= 4 || worry ? 'hour' : 'round'
    if (off[key]) key = D.fall_back.find(o => !off[o])
    const top = P.filter(x => x[1]).sort((a, b) => b[1] - a[1]).map(x => x[0].toLowerCase()), times = [...p.times_past, '4 am']
    const head = { now: 'See now', hour: 'See within the hour', measure: 'Take the readings first', round: comfort ? 'Ask if she is comfortable' : 'Next round is fine' }[key].replace('she is', p.sex === 'F' ? 'she is' : 'he is')
    const say = blank ? `No full set of readings since ${p.times_past.at(-1)}. Nobody knows how this person is.` : comfort ? 'Comfort care only. The number doesn’t lead here.' : key === 'now' ? (rise >= 3 ? `Score ${n}, up from ${n - rise} in the last 12 hours.${worry ? ' The nurse is worried.' : ''}` : worry ? `Score ${n}, and the nurse is worried.` : steady && seen ? `Score ${n}. Steady all night and already seen. Seven or more still needs someone now, unless a senior doctor has written another plan for this patient.` : `Score ${n}. Seven or more needs someone now.`)
      : key === 'hour' ? (steady && seen ? `Score ${n}, but steady all night, and a doctor has seen it.` : `Score ${n}.${three ? ' One reading is far out of range.' : ''}${rise >= 3 ? ` Up ${rise} in 12 hours.` : ''}${worry ? ' The nurse is worried.' : ''}`) : `Score ${n}${rise < 0 || n < past.at(-1) ? `, down from ${past.at(-1)}` : ', and not climbing'}.`
    return {
      key, head, say, n, past, tone: key === 'now' ? 'now' : key === 'measure' ? 'ask' : key === 'round' ? 'wait' : '', settled: key === 'now' || comfort ? ['nurse is worried', 'breathing rate', 'heart rate', 'temperature', 'oxygen', 'systolic pressure'] : ['heart rate', 'temperature', 'oxygen', 'systolic pressure'],
      chip: D.options[key].name, short: blank ? `Nothing since ${p.times_past.at(-1)}` : comfort ? 'Comfort care only' : rise >= 3 ? `Up ${rise} in 12 hours${worry ? ', nurse worried' : ''}` : steady ? 'High, but steady all night' : n < past.at(-1) ? 'Getting better' : worry ? 'Nurse is worried' : 'Steady',
      rank: { now: 300, measure: 200, hour: 100, round: 0 }[key] + (comfort ? 15 : n || 0) - (key === 'now' && steady && seen ? 20 : 0), working: [5, 7, 12, 3, 20, ...past, rise, 4, 15, 30],
      pic: { type: 'line', title: 'Early warning score, last 12 hours', x: times, y: [...past, n], lines: [{ at: 7, label: '7: someone now', small: '7: now' }, { at: 5, on: true, label: '5: within the hour', small: '5: hour' }], note: blank ? 'The last point is missing, and a gap is never read as good news.' : top.length ? `Most of it comes from ${top.slice(0, 3).join(', ')}.` : 'Every reading is in range.' },
      checks: [
        ['Score', blank ? 'ask' : n >= 5 ? 'hot' : 'ok', blank ? 'Can’t be worked out.' : `${n} of 20.${top.length ? ` ${top.slice(0, 3).map((t, i) => (i ? t : t[0].toUpperCase() + t.slice(1))).join(', ')}.` : ''}`],
        ['Direction', blank ? 'ask' : rise >= 3 ? 'hot' : 'ok', blank ? 'Not known.' : rise >= 3 ? `Up ${rise} from its lowest point in 12 hours.` : n < past.at(-1) ? 'Coming down.' : 'Not climbing.'],
        ['Usual for this person', steady ? 'ok' : 'ok', low ? 'Oxygen of 88 to 92% is the goal here, so it is scored that way.' : steady ? 'The same all night.' : 'No special oxygen goal.'],
        ['The nurse', worry ? 'hot' : f['nurse is worried'] == null ? 'ask' : 'ok', worry ? 'Worried. That counts by itself.' : f['nurse is worried'] == null ? 'Nobody has asked yet.' : 'Not worried.']
      ],
      options: {
        now: { for: [key === 'now' ? 'This is how people look some hours before they collapse.' : 'If your gut says so, go.'], against: [key === 'now' ? 'Others wait while you are here.' : `Nothing here says now.${n != null ? ` The score is ${n}.` : ''}`] },
        hour: { for: [n >= 5 ? 'A score of 5 or more should be seen, even when it is steady.' : 'A short look settles doubt.'], against: [key === 'now' ? 'An hour is long when a score is climbing like this.' : 'Could drift to the morning. Put a time on it.'] },
        measure: { for: [blank ? 'Two minutes, and then you know.' : 'A second full set shows whether it was a one-off.'], against: [blank ? 'If this person looks unwell, don’t wait for the numbers.' : 'The readings are already complete.'] },
        round: { for: [key === 'round' ? 'Lets this person sleep, and frees you for others.' : 'Lets this person sleep.'], against: [comfort ? 'Pain or distress can’t wait until morning, so ask.' : key === 'round' ? 'The next set is four hours away.' : 'Too long to leave this.'] }
      },
      next: {
        now: [['Go to the bedside now. The nurse repeats the readings', 'Doctor on call, within 15 minutes'], ['If nobody has come, call the rapid response team', 'Nurse in charge, at 4:20 am'], ['Think about infection, bleeding, a clot and the lungs', 'Doctor on call'], ['Readings every 30 minutes until it settles', 'Bedside nurse']],
        hour: [['See this patient after the first one', 'Doctor on call, by 5 am'], ['Repeat the readings. Call at once if the score rises by 2', 'Bedside nurse, 4:30 am']],
        measure: [['Full set of readings, and ask how the patient feels', 'Bedside nurse, in 5 minutes'], ['The list is worked out again as soon as they are in', 'The tool'], ['If the patient looks unwell, call without waiting', 'Bedside nurse']],
        round: comfort ? [['Ask about pain, breathing and distress', 'Bedside nurse, now'], ['Call if comfort medicines aren’t enough', 'Bedside nurse'], ['Switch off the score alerts for this patient', 'Ward doctor, in the morning']] : [['Next full set of readings', 'Bedside nurse, 8 am'], ['Call sooner if the nurse is worried', 'Bedside nurse']]
      },
      words: {
        'Doctor': blank ? `${p.last}, ${p.bed}. No full readings since ${p.times_past.at(-1)}. Last score ${past.at(-1)}.` : `${p.last}, ${p.bed}. ${p.why}. Early warning score ${n}, was ${past.join(', ')}. Breathing ${now.breaths}, oxygen ${now.oxygen}%${now.on ? ' on oxygen' : ''}, pressure ${now.pressure}, heart rate ${now.heart}.${worry ? ' The nurse is worried.' : ''}`,
        'Nurse': { now: 'The doctor has been asked to come now. Please repeat the readings, and stay close. If nobody is here by 4:20 am, call the rapid response team.', hour: 'The doctor will come within the hour. Please repeat the readings at 4:30 am, and call if anything gets worse.', measure: 'Please take a full set of readings now. If the patient looks unwell, call first and measure second.', round: comfort ? 'This patient is having comfort care only. Please ask about pain and breathing. The score doesn’t matter here.' : 'No extra visit is planned. Call if you are worried. You don’t need a number to call.' }[key],
        'Patient': { now: 'Your readings have changed tonight, so a doctor is coming to check on you now.', hour: 'A doctor will come and see you within the hour, just to check.', measure: 'I’m sorry to wake you. I need to check your blood pressure, breathing and temperature.', round: comfort ? 'Is anything hurting? Is there anything that would make you more comfortable?' : 'Your readings are fine. Try to get some sleep.' }[key]
      }
    }
  }
  const row = (f, p, r) => [[`${p.last}, ${p.first}`, `${p.age} ${p.sex}, ${p.bed}`], p.why, [[...r.past, r.n], ''], r.n == null ? ['Not taken', `was ${r.past.at(-1)}`] : [String(r.n), `was ${r.past.at(-1)}`], f['nurse is worried'] === 1 ? 'Worried' : f['nurse is worried'] === 0 ? 'Not worried' : 'Not asked']
  const all = Q => { const a = Q[0], hi = [...Q].filter(x => x.r.n != null).sort((x, y) => y.r.n - x.r.n)[0], m = Q.filter(x => x.r.key === 'measure'); return { head: a.r.key === 'round' ? 'Nobody needs you right now' : `${a.r.key === 'measure' ? 'Check' : 'See'} ${a.p.last} first`, say: `${a.r.say}${hi.p !== a.p && a.r.n != null && hi.r.n > a.r.n ? ' The highest number on the ward is someone else.' : ''}${m.length && m[0] !== a ? ` Then ${m.map(x => x.p.last).join(', ')}: no readings since ${m[0].p.times_past.at(-1)}.` : ''}`, open: a.p.id } }
  return { decide, row, all, parts, total }
}
if (typeof module !== 'undefined') module.exports = Logic
