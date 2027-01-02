/* The referral pile: one stomach and bowel clinic, and who is seen when.

   Each letter is read for the same few facts. Then the first of these that fits decides:
   1. Emergency today: bleeding now, yellow skin with fever, or six or more bloody stools a day with fever, a fast heart or a low hemoglobin
      (the Truelove and Witts signs of severe colitis).
   2. Same week: signs that often mean cancer or a fast bowel inflammation. Trouble swallowing with weight loss or age 55 or more, new yellow skin,
      a positive stool test with low iron or weight loss, or bloody stools with a very high calprotectin.
   3. This month: a positive stool test, or low iron with low hemoglobin, in someone who feels well. Trouble swallowing with no other sign.
      Bowel symptoms in someone whose parent, brother, sister or child had bowel cancer.
   4. Written advice: none of these. The family doctor gets an answer in days, instead of a visit in months.
   A test that would settle it, and wasn't done, is asked for first. Nobody is moved down because a fact is missing. */
const Logic = (E, D) => {
  
  function decide(f, p, off) {
    const h = f.hemoglobin, lowH = h != null && h < (p.sex === 'F' ? 12 : 13), iron = lowH && f.ferritin != null && f.ferritin < 45 && (p.sex === 'M' || f.age >= 50), fit = f['stool blood test'], cal = f.calprotectin, thin = f['losing weight'] === 1
    const fh = f['close relative with bowel cancer'] === 1, nb = f['bloody stools a day'], hr = f['heart rate'], bowel = f['change in bowel habit'] === 1 || f['blood in the stool'] === 1
    const with_ = f.fever === 1 ? 'fever' : hr > 90 ? 'a fast heart' : h != null && h < 10.5 ? 'a low hemoglobin' : '', colitis = nb >= 6 && with_ !== ''
    const R = [
      ['today', f['bleeding now'] === 1, 'Heavy bleeding now', 'This can’t wait for a clinic.'],
      ['today', f['yellow skin'] === 1 && f.fever === 1, 'Yellow skin with fever', 'An infected bile duct can turn dangerous within hours.'],
      ['today', colitis, `Six or more bloody stools a day, with ${with_}`, 'This can be severe colitis, which is treated in hospital.'],
      ['week', f['trouble swallowing'] === 1 && (thin || f.age >= 55), thin ? 'Trouble swallowing and losing weight' : 'New trouble swallowing at this age', 'This has to be looked at with a scope, soon.'],
      ['week', f['yellow skin'] === 1, 'New yellow skin', 'Something may be blocking the bile duct, so a scan can’t wait.'],
      ['week', fit >= 10 && (iron || thin), iron ? 'Blood in the stool test and low iron' : 'Blood in the stool test and losing weight', 'Together they raise the chance of bowel cancer.'],
      ['week', cal >= 250 && f['blood in the stool'] === 1, 'Bloody stools and a very high calprotectin', 'This looks like bowel inflammation, and it can worsen in days.'],
      ['month', fit >= 10, 'Blood in the stool test', 'Needs a look inside, but not this week.'], ['month', iron, 'Low iron and low hemoglobin', 'Needs a look inside, but not this week.'],
      ['month', cal >= 250, 'A very high calprotectin', 'Needs a look inside, but not this week.'], ['month', thin && f.age >= 50, 'Losing weight at this age', 'Needs an answer, but not this week.'],
      ['month', f['trouble swallowing'] === 1, 'Trouble swallowing', 'Needs a scope. The signs that would make it urgent are absent.'], ['month', fh && bowel, 'Bowel symptoms, and a close relative had bowel cancer', 'Needs a look inside, but not this week.']
    ].filter(x => x[1]), hit = R[0]
    const needs = [bowel && f.age >= 45 && fit == null && 'stool blood test', bowel && f.age < 45 && cal == null && 'calprotectin'].filter(Boolean)
    let key = hit ? hit[0] : needs.length ? 'test' : 'advice'; if (off[key]) key = D.fall_back.find(o => !off[o])
    const ask = key === 'test', need = needs[0] || 'missing test'
    const head = ask ? 'One test first, then decide' : { today: 'Send to the emergency department today', week: 'Same week', month: 'This month', advice: 'Written advice' }[key]
    const alarms = [f['trouble swallowing'] && 'trouble swallowing', f['yellow skin'] && 'yellow skin', thin && 'weight loss', f['blood in the stool'] && 'blood in the stool', iron && 'low iron', fh && 'a close relative with bowel cancer'].filter(Boolean)
    const say = ask ? `The letter leaves out the ${need}. It could move this person up, and it takes days.` : hit ? `${hit[2]}. ${hit[3]}` : 'No warning sign in the letter, and the tests are reassuring. Advice helps sooner than a visit.'
    return {
      key, head, say, tone: ask ? 'ask' : key === 'today' || key === 'week' ? 'now' : key === 'advice' ? 'wait' : '', quotes: p.quotes, settled: [...(needs.length && !hit ? ['stool blood test', 'calprotectin'].filter(x => !needs.includes(x)) : ['stool blood test', 'calprotectin']), ...(f['blood in the stool'] === 1 && key !== 'today' ? [] : ['bloody stools a day'])], chip: ask ? 'Test first' : { today: 'Emergency today', week: 'Same week', month: 'This month', advice: 'Written advice' }[key], short: ask ? `No ${need} in the letter` : hit ? hit[2] : 'No warning signs', late: p.waiting > { today: 1, week: 7, month: 30, advice: 7, test: 7 }[key],
      rank: (ask ? 150 : { today: 400, week: 300, month: 200, advice: 0 }[key]) + p.waiting, working: [10, 250, 45, 55, 50, 7, 30, 12, 13, 6, 90, 10.5],
      pic: null,
      checks: [
        ['Warning signs', alarms.length ? 'hot' : 'ok', alarms.length ? `${alarms.join(', ')}.`.replace(/^./, c => c.toUpperCase()) : 'None in the letter.'],
        ['Stool blood test', fit == null ? (needs.includes('stool blood test') ? 'ask' : 'ok') : fit >= 10 ? 'hot' : 'ok', fit == null ? (needs.includes('stool blood test') ? 'Not done, and it matters here.' : 'Not done. It wouldn’t change this.') : `${fit} µg/g. ${fit >= 10 ? 'Positive is 10 or more.' : 'Under 10 is reassuring.'}`],
        ['Iron and hemoglobin', iron ? 'hot' : 'ok', h == null ? 'Not in the letter.' : `Hemoglobin ${h}${f.ferritin == null ? '' : `, ferritin ${f.ferritin}`}.`],
        ['Bowel inflammation', colitis || cal >= 250 ? 'hot' : cal == null && needs.includes('calprotectin') ? 'ask' : 'ok', `${cal == null ? 'No calprotectin in the letter.' : `Calprotectin ${cal} µg/g.`}${f['blood in the stool'] === 1 ? (nb == null ? ' Nobody has counted the bloody stools.' : ` ${nb} bloody stools a day.`) : ''}`],
        ['Waiting so far', p.waiting > 7 ? 'hot' : 'ok', `${p.waiting} ${p.waiting === 1 ? 'day' : 'days'}.`]
      ],
      options: {
        today: { for: [key === 'today' && hit ? `${hit[2]} can turn dangerous within hours.` : 'Fastest way to be seen.'], against: [key === 'today' ? 'A long wait in a crowded department. Call ahead.' : 'Nothing in the letter needs an emergency department.'] },
        week: { for: [key === 'week' && hit ? `${hit[2]}. ${/calprotectin/.test(hit[2]) ? 'Bowel inflammation can worsen within days.' : 'If this is cancer, weeks matter.'}` : 'Settles worry quickly.'], against: [key === 'week' ? `Uses one of ${D.slots} same-week places.` : key === 'today' ? 'Too slow.' : 'Takes a place from someone with warning signs.'] },
        month: { for: [key === 'month' ? 'Soon enough to be safe, and the scope can be booked at the same visit.' : 'Keeps this person in view.'], against: [key === 'advice' ? 'A month’s wait for an answer that could come this week.' : key === 'month' ? 'If weight falls or bleeding starts, this must move up.' : 'Too slow for these signs.'] },
        test: { for: [ask ? `The ${need} sorts this better than symptoms do, and it takes days.` : 'Right if the letter leaves something out.'], against: [ask ? 'It adds a step. Someone must chase it, or the letter is lost.' : hit ? 'There is already enough to act on.' : 'The tests that matter are in the letter.'] },
        advice: { for: [key === 'advice' ? 'An answer in days. In one Canadian service, most questions about older adults were settled without a visit.' : 'Frees a clinic place.'], against: [key === 'advice' ? 'Nobody has examined this person here. The letter must say what should bring them back.' : 'There are warning signs, so this person needs to be seen.'] }
      },
      next: {
        today: [['Phone the patient, and the family doctor', 'Triage nurse, now'], ['Call the emergency department to expect them', 'Clinic doctor, now'], ['Confirm that they arrived', 'Triage nurse, this afternoon']],
        week: [['Phone the patient with the date', 'Booking desk, today'], ['Hold a scope place next to the visit', 'Booking desk'], ['Tell the family doctor the date, and what to watch for', 'Letter, drafted']],
        month: [['Send the date', 'Booking desk, this week'], ['Blood tests before the visit', 'Family doctor, listed in the letter'], ['Say what should move this up: weight loss, bleeding, trouble swallowing', 'Letter, drafted']],
        test: [[`Ask for the ${need}`, 'Family doctor, this week'], ['When the result is in, the letter is read again', 'The tool, the same day'], ['If nothing is back in 2 weeks, chase it', 'Triage nurse']],
        advice: [['Written advice, drafted for you to change and sign', 'Clinic doctor'], ['Say what should bring this person back to us', 'In the letter']]
      },
      words: {
        'Clinic': `${f.age}-year-old, waiting ${p.waiting} ${p.waiting === 1 ? 'day' : 'days'}. ${alarms.length ? `Warning signs: ${alarms.join(', ')}.` : 'No warning signs.'} ${fit == null ? '' : `Stool blood test ${fit}. `}${h == null ? '' : `Hemoglobin ${h}. `}${{ today: 'This points to the emergency department today.', week: 'This points to a visit this week.', month: 'This points to a visit within the month.', test: `This needs the ${need} first.`, advice: 'This can be answered in writing.' }[key]}`,
        'Family doctor': { today: 'Thank you for this letter. We think this can’t wait for a clinic. Please send the patient to the emergency department today. We have called ahead.', week: `Thank you for this letter. We will see your patient this week. ${f['yellow skin'] === 1 ? 'If fever, shaking, confusion or belly pain starts, please send them to the emergency department the same day.' : 'Please call us if anything gets worse before then.'}`, month: 'Thank you for this letter. We will see your patient within a month. Please write again if there is weight loss, bleeding or trouble swallowing, and we will bring it forward.', test: `Thank you for this letter. Before we decide, please send the ${need}. We will look again as soon as it is back.`, advice: 'Thank you for this letter. Nothing here suggests serious disease. Our advice is below. Please write again if there is weight loss, bleeding, or if this isn’t better in three months.' }[key],
        'Patient': { today: 'The specialist has read your doctor’s letter and wants you to be seen in the emergency department today.', week: 'The specialist has read your doctor’s letter and would like to see you this week.', month: 'The specialist has read your doctor’s letter and will see you within a month. Call us if you lose weight, bleed or have trouble swallowing.', test: 'The specialist has read your doctor’s letter. One more test is needed first, and your doctor will arrange it.', advice: 'The specialist has read your doctor’s letter and has sent advice, so you don’t have to wait for a visit.' }[key]
      }
    }
  }
  const row = (f, p, r) => [[`${p.last}, ${p.first}`, `${p.age} ${p.sex}`], p.asks, [`${p.waiting} ${p.waiting === 1 ? 'day' : 'days'}`, ''], f['stool blood test'] == null ? 'Not done' : `${f['stool blood test']} µg/g`, f.hemoglobin == null ? 'Not sent' : String(f.hemoglobin)]
  const all = Q => { const c = k => Q.filter(x => x.r.key === k).length, t = c('today'), w = c('week'), n = c('advice') + c('test'); return { head: `${t ? `${t} today, ` : ''}${w} this week, ${c('month')} this month`, say: `${w > D.slots ? `That is ${w - D.slots} more than the ${D.slots} same-week places, so open another. ` : ''}Longest wait first. The other ${n} need only written advice or one test.`, open: Q[0].p.id } }
  return { decide, row, all }
}
if (typeof module !== 'undefined') module.exports = Logic
