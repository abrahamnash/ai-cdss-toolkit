/* The nodule nobody followed up.

   1. Read the old report: how big is the spot, and what kind? Every fact keeps the words it came from.
   2. When was the next scan due? (Fleischner Society 2017, for spots found by chance in adults of 35 or more)
        solid: under 6 mm none, 6 to 8 mm in 6 to 12 months, over 8 mm in about 3 months
        ground glass, 6 mm or more: 6 to 12 months. Part solid, 6 mm or more: 3 to 6 months
   3. Did anyone act? A booking, a scan somewhere else, or an older scan that shows no growth for two years all count.
   4. If nobody did: who owns it now, and has the patient been told? */
const Logic = (E, D) => {
  const due = (size, kind) => size < 6 ? null : kind === 'Solid' ? (size > 8 ? [3, 3] : [6, 12]) : kind === 'Part solid' ? [3, 6] : [6, 12]
  /* "9 mm solid nodule" -> {size, kind, quote}. Blank if the report doesn't say. */
  function read(text) {
    const m = text.match(/(\d+(?:\.\d+)?)\s*mm\s+(part[- ]solid|ground[- ]glass|solid)[^.]*/i)
    return m ? { size: +m[1], kind: { p: 'Part solid', g: 'Ground glass', s: 'Solid' }[m[2][0].toLowerCase()], quote: m[0] } : { size: null, kind: null, quote: '' }
  }
  const MONTHS = ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December'], NOW = 2027 * 12
  const date = ago => { const m = Math.round(NOW - ago); return `${MONTHS[((m % 12) + 12) % 12]} ${Math.floor(m / 12)}` }

  function decide(f, p, off) {
    const size = f['nodule size'], kind = f['nodule type'], t = f['months since the scan'], w = due(size, kind), late = w ? t - w[1] : 0, open = w && t >= w[0], booked = f['next scan booked'] === 1, elsewhere = f['scanned or seen elsewhere'] === 1, special = f['cancer before or weak immunity'] === 1 || f.age < 35
    const optional = size < 6 && kind === 'Solid' && f['has smoked'] === 1, grew = f['older scan'] === 'Smaller then', old = f['older scan'] === 'Same size' && kind === 'Solid' && !special, big = size > 8 && kind === 'Solid' || size >= 6 && kind === 'Part solid'
    let key = elsewhere ? 'close' : grew ? 'clinic' : old || (!w && !special) ? 'close' : booked ? 'wait' : special || (open && big) ? 'clinic' : open ? 'book' : 'wait'
    if (off[key]) key = D.fall_back.find(o => !off[o])
    const an = size === 8 || size === 11 || size === 18 ? 'An' : 'A', s = n => `${n} ${n === 1 ? 'month' : 'months'}`, lost = w && late > 0 && !booked && !elsewhere && !old
    const head = grew && key === 'clinic' ? 'It has grown. Call the lung clinic' : { clinic: special && !open ? 'Ask the lung clinic' : 'Scan now, and call the lung clinic', book: late > 0 ? 'Book the scan now' : 'The scan is due. Book it', wait: booked ? 'Booked. Check that it happens' : 'Not due yet. Set the date', close: optional && !elsewhere && !old ? 'Close it, or scan once more at 12 months. Your choice' : 'Nothing more to do. Close it' }[key]
    const say = key === 'close' ? (elsewhere ? 'It has been looked at somewhere else. Get that report, then close this.' : old ? 'An older scan shows the same size two years before. A solid spot that doesn’t grow is very unlikely to be cancer.' : `At ${size} mm, a spot found by chance needs no more scans in most people.${optional ? ' For people at higher risk, such as those who have smoked, the guideline leaves a scan at 12 months open. That choice is yours.' : ''}`)
      : grew ? 'It is bigger than on the older scan. That needs looking at now, whatever the timetable says.'
      : booked ? `The next scan is booked. ${w ? `It ${late > 0 ? 'was due in' : 'is due by'} ${date(t - w[1])}.` : ''}` : lost ? `${an} ${size} mm spot was seen ${s(t)} ago. The next scan was due in ${date(t - w[1])}. Nobody booked it.` : special ? 'Cancer before, weak immunity or a young age: the usual timetable doesn’t fit.' : open ? `${an} ${size} mm spot, ${s(t)} ago. The window for the next scan is open until ${date(t - w[1])}.` : `The next scan is due from ${date(t - w[0])}. Nothing is booked yet.`
    return {
      key, head, say, late, lost, due: w ? date(t - w[1]) : 'No scan needed', scanned: date(t), tone: key === 'clinic' || lost ? 'now' : key === 'close' && optional && !elsewhere && !old ? 'ask' : key === 'close' || booked ? 'wait' : '', quotes: [read(p.report).quote].filter(Boolean), settled: key === 'close' || key === 'wait' ? ['patient was told', 'scanned or seen elsewhere', 'older scan'] : [],
      chip: lost ? 'Lost' : D.options[key].name, short: lost ? `Due ${date(t - w[1])}, nothing booked` : booked ? 'Booked' : key === 'close' ? (elsewhere ? 'Done elsewhere' : 'No scan needed') : open ? 'Due now' : `Due from ${w ? date(t - w[0]) : 'now'}`, rank: lost ? 100 + late + (big ? 20 : 0) : key === 'clinic' ? 80 : key === 'book' ? 60 : key === 'wait' ? 20 : 0, working: [6, 8, 2, 3, 12, late, date(t - (w ? w[1] : 0)), date(t - (w ? w[0] : 0)), date(t)],
      pic: w ? { type: 'time', title: 'From the scan to today', from: 0, to: Math.max(t, w[1]) + .01, spans: lost ? [{ from: w[1], to: t, label: `${s(late)} with nobody acting` }] : [], marks: [{ at: 0, kind: 'full', label: date(t), sub: 'Spot seen' }, { at: w[1], kind: booked ? 'full' : 'open', label: date(t - w[1]), sub: booked ? 'Booked' : 'Next scan due', key: true }, ...(Math.abs(t - w[1]) > .5 ? [{ at: t, kind: 'full', label: 'Today', key: true }] : [])] } : null,
      checks: [
        ['Read from the report', 'ok', `${size} mm, ${kind.toLowerCase()}.`],
        ['Next scan', lost ? 'hot' : 'ok', w ? `Due by ${date(t - w[1])}.${late > 0 ? ` That was ${s(late)} ago.` : ''}` : 'None needed for a spot this small, in most people.'],
        ['Booked', booked || key === 'close' ? 'ok' : 'hot', booked ? 'Yes.' : 'No order and no booking in this record.'],
        ['Risk', f['has smoked'] === 1 || special ? 'hot' : 'ok', [f['has smoked'] === 1 ? 'Has smoked' : 'Never smoked', `age ${f.age}`, f['cancer before or weak immunity'] === 1 ? 'cancer before or weak immunity' : ''].filter(Boolean).join(', ') + '.'],
        ['Older scan', grew ? 'hot' : f['older scan'] == null ? 'ask' : 'ok', grew ? 'It was smaller then.' : f['older scan'] == null ? 'Nobody has looked for one.' : f['older scan'] === 'Same size' ? `The same size two years before.${kind === 'Solid' ? '' : ' For this type, two years isn’t long enough to be sure.'}` : 'There isn’t one.'],
        ['Patient told', f['patient was told'] == null ? 'ask' : f['patient was told'] ? 'ok' : 'hot', f['patient was told'] == null ? 'Nothing in the record says so.' : f['patient was told'] ? 'Yes.' : 'No.']
      ],
      options: {
        clinic: { for: [big ? 'At this size, a scan alone may not be enough. The clinic can go on to a special scan or a sample.' : 'The clinic owns it from then on, so it can’t be lost again.'], against: [big || special ? 'Most spots still turn out harmless, and the wait for news is hard.' : 'More than this spot needs, and it takes a clinic slot from someone else.'] },
        book: { for: ['Shows whether it has grown. That is the question that matters most.'], against: [big ? 'If it has grown, a second wait for the clinic begins.' : key === 'close' ? 'Radiation and worry, with little to gain.' : 'Another scan, and a few days of worry.'] },
        wait: { for: [booked ? 'It is already arranged.' : 'Too early to show growth.'], against: [booked ? 'Bookings get missed. Someone must check.' : lost ? 'It has waited long enough.' : 'It can get lost again unless the date is set now.'] },
        close: { for: [key === 'close' ? 'Spares a scan, and a worry.' : 'Right if it was dealt with somewhere else.'], against: [key === 'close' ? 'Write down why, so that nobody reopens it by mistake.' : 'If this is cancer, closing it is how it is missed.'] }
      },
      next: {
        clinic: [[f['patient was told'] === 1 ? 'Call the patient with the plan' : 'Call the patient first. Say sorry for the delay, and explain', 'Your team, today'], ['Chest CT order, drafted for you to sign', 'Chest CT, this week'], ['Letter to the lung nodule clinic, with the old scan', 'Drafted for you to sign'], [`Owner from now on: ${p.owner}`, 'If the scan isn’t done in 14 days, it comes back to the top of this list']],
        book: [[f['patient was told'] === 1 ? 'Call the patient with the date' : 'Call the patient first, and explain', 'Your team, today'], ['Chest CT order, drafted for you to sign', 'Chest CT, within 2 weeks'], [`Owner from now on: ${p.owner}`, 'If the scan isn’t done in 30 days, it comes back to the top of this list']],
        wait: [[booked ? 'Check that the scan was done' : 'Set the date and the order now', booked ? 'The tool, the day after' : 'Drafted for you to sign'], [`Owner: ${p.owner}`, 'Comes back to this list if nothing happens'], ['Make sure that the patient knows the date too', 'Your team']],
        close: [[elsewhere ? 'Ask for the other report, and file it' : 'Write the reason in the record', 'Your team'], ['Tell the patient and the family doctor that it is settled', 'Letter, drafted']]
      },
      words: {
        Doctor: `Incidental ${size} mm ${kind.toLowerCase().replace(' ', '-')} nodule, ${date(t)}. ${w ? `Follow-up due by ${date(t - w[1])}${late > 0 ? `, ${s(late)} late` : ''}.` : 'No routine follow-up.'} ${booked ? 'Scan booked.' : 'Nothing booked.'} ${f['has smoked'] === 1 ? 'Has smoked.' : 'Never smoked.'} ${{ clinic: 'This supports a CT now with lung clinic review.', book: 'This supports a CT now.', wait: 'This supports waiting for the scan date.', close: 'This supports closing it.' }[key]}`,
        Patient: key === 'close' ? 'A small spot was seen on your lung scan. We have checked it, and you don’t need any more scans for it.' : key === 'wait' ? 'A small spot was seen on your lung scan. Most are harmless. We will scan it again to make sure that it isn’t growing.' : `When you had your scan in ${date(t)}, it also showed a small spot on your lung. ${late > 0 ? 'You should have had another scan by now, and we are sorry that it was missed.' : 'It is time for your next scan.'} Most spots like this are harmless, but we want to check it soon.`,
        'Lung clinic': `${p.last}, ${p.age}. ${size} mm ${kind.toLowerCase().replace(' ', '-')} nodule on CT in ${date(t)}, found by chance. ${f['has smoked'] === 1 ? 'Has smoked.' : 'Never smoked.'} ${f['older scan'] == null ? 'No older scan found yet.' : grew ? 'It was smaller on an older scan.' : ''} ${late > 0 && !booked ? `Follow-up is ${s(late)} late.` : ''}`
      }
    }
  }
  const row = (f, p, r) => [[`${p.last}, ${p.first}`, `${p.age} ${p.sex}`], [`${f['nodule size']} mm, ${f['nodule type'].toLowerCase()}`, ''], [r.scanned, `for ${p.reason}`], r.due, p.owner_short]
  const all = Q => { const L = Q.filter(x => x.r.lost), a = L[0] || Q[0]; return { head: L.length ? `${L.length} lost. Start with ${a.p.last}` : 'Nothing is lost today', say: L.length ? a.r.say : 'Every spot has a date, or doesn’t need one.', open: a.p.id } }
  return { decide, row, all, due, read }
}
if (typeof module !== 'undefined') module.exports = Logic
