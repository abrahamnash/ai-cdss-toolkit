/* The right bed: intensive care, ward or home for pneumonia in the emergency department.

   Two counts, kept apart because they answer different questions.
   1. CURB-65: how likely is death within 30 days? Low counts can often go home.
   2. The signs of severe pneumonia (ATS/IDSA): three or more of nine, or a major sign, means intensive care or close watching.
      The two major signs are a drug to hold blood pressure up, and a breathing machine.
   CURB-65 leaves out oxygen, so a young person can score low and still need intensive care. That gap is what this tool is for.
   Then the things no score holds: oxygen need, keeping tablets down, someone at home, and what the person wants. */
const Logic = (E, D) => {
  const counts = f => {
    const curb = [['Confused', f['new confusion'] === 1], ['Urea raised', f['blood urea nitrogen'] > 19], ['Breathing 30 or more', f['breathing rate'] >= 30], ['Low pressure', f['systolic pressure'] < 90 || f['diastolic pressure'] <= 60], ['65 or older', f.age >= 65]]
    const pf = f['oxygen ratio']
    const signs = [['Breathing 30 or more', f['breathing rate'] >= 30], ['Poor oxygen transfer', pf == null ? null : pf <= 250], ['More than one lobe', f['more than one lobe'] === 1], ['Confused', f['new confusion'] === 1], ['Urea raised', f['blood urea nitrogen'] >= 20],
      ['Low white cells', f['white cells'] < 4], ['Low platelets', f.platelets < 100], ['Cold', f.temperature < 96.8], ['Needs fluid for pressure', f['systolic pressure'] < 90]]
    return { curb, signs, c: curb.filter(x => x[1]).length, s: signs.filter(x => x[1]).length, blank: pf == null }
  }

  function decide(f, p, off) {
    const k = counts(f), vent = f['on a breathing machine'] === 1, major = f['needs a drug to hold pressure'] === 1 || vent, severe = major || k.s >= 3, maybe = !severe && k.blank && k.s === 2
    const low = f.oxygen < 92, tablets = f['keeps tablets down'], home = f['someone at home'], stay = low || tablets === 0 || home === 0
    let key = severe ? 'icu' : k.c >= 2 || stay || k.s === 2 ? 'ward' : 'home', tone = severe ? 'now' : key === 'home' ? 'wait' : ''
    if (severe && f['wants intensive care'] === 0) key = 'ward'
    if (off[key]) key = D.fall_back.find(o => !off[o])

    const on = k.signs.filter(x => x[1]).map(x => x[0].toLowerCase()), beds = f['intensive care bed free'] === 0
    const head = key === 'icu' ? 'Intensive care tonight' : severe ? 'Ward, with full ward care' : maybe ? 'Ward for now. Send a blood gas' : key === 'ward' ? 'A ward bed' : home == null || tablets == null ? 'Could go home, if two things are true' : 'Home, with a check in two days'
    if (head.startsWith('Could')) tone = 'ask'
    if (maybe) tone = 'ask'
    const say = key === 'icu' ? `${vent ? 'Already on a breathing machine.' : major ? 'Blood pressure needs a drug to hold it up.' : `${k.s} signs of severe pneumonia. Three is the line.`}${k.c < 3 ? ` The usual score is only ${k.c} of 5, and it doesn’t count oxygen.` : ''}`
      : severe ? 'The pneumonia is severe, but this person does not want intensive care.'
      : maybe ? 'Two signs of severe pneumonia, and the blood gas could be the third.'
      : key === 'ward' ? (k.c >= 2 ? `The usual score is ${k.c} of 5, which is too high for home. ${k.s} ${k.s === 1 ? 'sign' : 'signs'} of severe pneumonia, under the line of three.` : low ? `The usual score is low, but oxygen is ${f.oxygen}% and that needs a bed.` : tablets === 0 ? 'The usual score is low, but tablets won’t stay down.' : home === 0 ? 'The usual score is low, but nobody is at home tonight.' : 'Two signs of severe pneumonia. One more would mean intensive care.')
      : `The usual score is ${k.c} of 5, and there ${k.s === 1 ? 'is 1 sign' : `are ${k.s} signs`} of severe pneumonia.`

    return {
      key, tone, head, say, working: [k.c, k.s, 5, 9, 3, 30, 65, 92], settled: key === 'icu' ? ['keeps tablets down', 'someone at home'] : key === 'home' ? ['oxygen ratio', 'wants intensive care'] : ['keeps tablets down', 'someone at home', 'wants intensive care'],
      chip: D.options[key].name, short: `${k.s} severe signs, score ${k.c} of 5`, rank: k.s * 10 + k.c + (key === 'icu' ? 100 : 0),
      pic: { type: 'boxes', title: 'Two counts, side by side', rows: [{ name: `The usual score, CURB-65: ${k.c} of 5`, items: k.curb.map(([t, on]) => ({ t, on })) }, { name: `Signs of severe pneumonia: ${k.s} of 9. Three means intensive care`, items: k.signs.map(([t, on]) => ({ t, on })) }] },
      checks: [
        ['Severe signs', severe ? 'hot' : k.blank ? 'ask' : 'ok', `${k.s} of 9${on.length ? `: ${on.join(', ')}` : ''}.`],
        ['Usual score', k.c >= 2 ? 'hot' : 'ok', `CURB-65 is ${k.c} of 5.`],
        ['Oxygen', low || (f['oxygen ratio'] != null && f['oxygen ratio'] <= 250) ? 'hot' : 'ok', `${f.oxygen}%${f['oxygen ratio'] == null ? ', no blood gas yet.' : `, with a blood gas ratio of ${f['oxygen ratio']}.`}`],
        ...(key === 'icu' ? [['Bed', beds ? 'hot' : 'ok', beds ? 'No intensive care bed is free here.' : 'One intensive care bed is free.']] : [['At home', home === 1 && tablets === 1 ? 'ok' : home == null || tablets == null ? 'ask' : 'hot', home === 1 && tablets === 1 ? 'Someone is there, and tablets stay down.' : home == null || tablets == null ? 'Not known yet.' : home === 0 ? 'Nobody is there tonight.' : 'Tablets won’t stay down.']])
      ],
      options: {
        icu: { for: [severe ? `${k.s >= 3 ? `${k.s} signs of severe pneumonia` : 'A major sign of severe pneumonia'}. People like this often worsen in the first day.` : 'Closest watching, if this moves fast overnight.', ...(k.signs[1][1] ? ['Oxygen is already poor, so help with breathing may be needed soon.'] : [])],
          against: [severe ? 'Lines, noise and a move at night.' : `Only ${k.s} of 9 severe signs. Little to gain, and the bed may be needed for someone else.`, ...(beds ? ['No bed is free here, so it means a transfer.'] : [])] },
        ward: { for: [severe ? 'Quicker to arrange, and familiar to the team.' : 'Oxygen, antibiotics and regular checks, with intensive care close by.'],
          against: [severe ? 'Checks are hours apart. Worsening could be missed until morning.' : k.c < 2 && !stay ? 'Most people this well recover at home.' : 'A hospital stay has its own risks: falls, infection, poor sleep.'] },
        home: { for: [k.c < 2 && !severe ? 'Low score. Most people recover faster in their own bed.' : 'Own bed, own food, no hospital infection.'],
          against: [severe ? 'Not safe with this many severe signs.' : k.c >= 2 ? `A score of ${k.c} carries more risk than home allows.` : low ? 'Needs oxygen.' : tablets === 0 ? 'Can’t keep antibiotics down.' : home === 0 ? 'Nobody to notice if it gets worse.' : 'It can turn in the first two days, so someone must check.'] }
      },
      next: {
        icu: [[beds ? 'Ask intensive care to come down and see this patient now' : 'Call intensive care and ask for the bed', 'Emergency doctor, now'], ...(beds ? [['Ask the transfer line for the nearest free bed', 'Nurse in charge, in the next 10 minutes']] : []), ['Stay with the patient: full set of readings every 15 minutes', 'Bedside nurse, until the move'], ['Draft note and handover are in Notes, for you to sign', 'Emergency doctor']],
        ward: [['Request a monitored ward bed', 'Nurse in charge'], ['Count the severe signs again, and call intensive care at three', 'Ward doctor, in 4 hours'], ['Draft note is in Notes, for you to sign', 'Emergency doctor']],
        home: [['Say what should bring them back: harder breathing, confusion, blue lips', 'Emergency nurse, before leaving'], ['Phone check booked', 'Family doctor’s office, in 2 days'], ['Draft letter is in Notes, for you to sign', 'Emergency doctor']]
      },
      words: {
        Doctor: `${p.age}-year-old with pneumonia. CURB-65 is ${k.c} of 5. ${on.length ? `Signs of severe pneumonia: ${on.join(', ')}.` : 'No signs of severe pneumonia.'} ${key === 'icu' ? 'This meets the line for intensive care or close monitoring.' : key === 'ward' ? 'This points to a ward bed, with the count repeated.' : 'This supports care at home with a check in two days.'}`,
        Patient: key === 'icu' ? 'The infection in your lungs is making it hard to get enough oxygen. We think the safest place tonight is a unit where a nurse is always close by.' : key === 'ward' ? 'You have an infection in your lungs. We would like you to stay, so that we can give you treatment and keep checking on you.' : 'You have an infection in your lungs, and you are well enough to get better at home. Come straight back if breathing gets harder or you feel confused.',
        'Intensive care': `Pneumonia, age ${p.age}. Breathing rate ${f['breathing rate']}, oxygen ${f.oxygen}%, pressure ${f['systolic pressure']} over ${f['diastolic pressure']}. ${f['oxygen ratio'] == null ? 'No blood gas yet.' : `Blood gas ratio ${f['oxygen ratio']}.`} ${on.length ? `Severe signs: ${on.join(', ')}.` : ''}`
      }
    }
  }
  return { decide, counts }
}
if (typeof module !== 'undefined') module.exports = Logic
