/* Blood: give red cells to a stable ward patient whose hemoglobin is falling, or wait?

   The order of thought:
   1. Is this person bleeding or in trouble? Then no number is needed.
   2. Which line fits this person? 7 for most, 8 with heart or blood vessel disease or after bone surgery (AABB 2023).
      After a heart attack the guideline gives no line. Under 8 the tool suggests blood. From 8 to under 10 the one large trial (MINT) did not settle it, so the tool says so and a senior doctor decides.
      One sign of trouble above the line (a fast heart, low pressure, or symptoms at rest) is not a reason for blood by itself. Someone examines first.
   3. Is the hemoglobin under that line, and is today's fall real or only chance? (HasItChanged, from the toolkit)
   4. What else should happen: find the cause, and take less blood for tests. */
const Logic = (E, D) => {
  const NOISE = 1.5, SWING = 2.71          // percent. Swing in healthy adults: 10.1515/cclm-2019-0658. Noise: a made-up lab, set it to your own
  const lineFor = f => f['heart attack this week'] === 1 ? [8, 'after a heart attack'] : f['heart disease'] === 1 ? [8, 'with heart disease'] : f['bone surgery this week'] === 1 ? [8, 'after bone surgery'] : [7, 'for a stable patient']

  function decide(f, p, off) {
    const h = f.hemoglobin, [line, why] = lineFor(f), before = p.before, c = E.changed(before, h, NOISE, SWING), day = Math.round((before - h) * 10) / 10
    const fast = day >= 2, signs = [f['heart rate'] > 110 && 'a fast heart', f['systolic pressure'] < 95 && 'low pressure', f['chest pain or breathless at rest'] === 1 && 'symptoms at rest'].filter(Boolean)
    const bleeding = f['bleeding now'] === 1, urgent = bleeding || fast || signs.length > 1, under = h < line, mi = f['heart attack this week'] === 1, grey = mi && !under && h < 10, lone = !under && !grey && signs.length === 1
    let key = off.give ? 'find' : urgent ? 'urgent' : under ? 'give' : grey || lone ? 'ask' : 'wait'
    const closest = !urgent && !under && h < line + .5
    const head = off.give ? 'No blood. Call the blood team' : { urgent: 'Act on the bleeding, not the number', give: 'Give blood', ask: grey ? 'Between 8 and 10 after a heart attack. A senior doctor decides' : 'One sign of trouble. Examine before asking for blood', wait: closest ? 'Wait, and look again tomorrow' : 'Wait. No blood today', find: '' }[key]
    const say = off.give ? 'This person does not accept blood. There are other ways to help, and they need starting today.' : urgent ? `${bleeding ? 'There are signs of bleeding' : fast ? `Hemoglobin fell ${day} since the last count` : 'More than one sign of trouble'}${signs.length ? `, with ${signs.join(' and ')}` : ''}. The count can look better than it is.`
      : key === 'give' ? `${h} is under the line of ${line} ${why}.`
      : key === 'ask' ? (grey ? `${h} is over the line of 8 and under 10. After a heart attack, the largest trial did not settle which is safer, and the guideline gives no line.` : `${h} is over the line of ${line}, but there is ${signs[0]}. That has many causes, and blood treats only one of them.`)
      : `${h} is above the line of ${line} ${why}, and there are no symptoms.${c.real || h >= before ? '' : ' Today’s dip is small enough to be chance.'}`
    return {
      key, head, say, tone: urgent || key === 'give' ? 'now' : key === 'ask' ? 'ask' : 'wait', settled: key === 'wait' ? ['accepts blood', 'blood sample ready'] : urgent ? [] : [],
      chip: D.options[key].name, short: `${h}, line ${line}`, rank: urgent ? 9 : key === 'give' ? 5 : key === 'ask' ? 4 : 1, working: [line, before, day, 7, 8, 10, c.percent.toFixed(0)],
      pic: { type: 'line', title: 'Hemoglobin, g/dL', x: p.days, y: [...p.trend, h], lines: [...new Set([7, 8, 10, line])].filter(v => v === line || v === 7 || mi && v === 10).map(v => ({ at: v, on: v === line, small: `line ${v}`, label: v === line ? `${v}: the line here` : v === 10 ? '10: the trial went no higher' : `${v}: most patients` })), note: c.real ? `The change from ${before} to ${h} is bigger than chance alone would explain.` : `From ${before} to ${h} could be chance. Two counts in an unchanged person can differ by this much.` },
      checks: [
        ['Bleeding', bleeding || fast ? 'hot' : 'ok', bleeding ? 'Signs of bleeding now.' : fast ? `Fell ${day} since the last count. Look for bleeding.` : 'No sign of it.'],
        ['Signs of trouble', signs.length ? 'hot' : 'ok', signs.length ? `${signs.join(', ')}.` : 'Heart rate and pressure are steady. No symptoms at rest.'],
        ['The line', under ? 'hot' : grey ? 'ask' : 'ok', `${line} g/dL ${why}. Now ${h}.${mi ? ' From 8 to under 10 is a judgement.' : ''}`],
        ['Is the fall real?', c.real && h < before ? 'hot' : 'ok', h >= before ? 'It has not fallen since the last count.' : c.real ? `Yes. From ${before} to ${h} is more than chance.` : `Not clear. From ${before} to ${h} can be chance.`],
        ['Risk from blood', f['heart failure or weak kidneys'] === 1 ? 'hot' : 'ok', f['heart failure or weak kidneys'] === 1 ? 'Heart failure or weak kidneys: extra fluid may flood the lungs.' : 'No heart failure or kidney disease on the list.']
      ],
      options: {
        wait: { for: [under ? 'Avoids a transfusion reaction and extra fluid.' : 'In trials, waiting for a lower count was as safe for most people.', 'Saves blood for someone who needs it now.'],
          against: [urgent ? 'Dangerous if this is bleeding.' : under ? `The count is under the line of ${line} ${why}.` : mi ? 'After a heart attack, waiting may do harm.' : 'The count could drop further overnight, so it must be looked at again.'] },
        give: { for: [under ? `Under the line of ${line} ${why}.` : 'Would lift the count, and may ease tiredness.', ...(mi ? ['In one large trial after a heart attack, more blood looked a little better, though that could be chance.'] : [])],
          against: [f['heart failure or weak kidneys'] === 1 ? 'Real risk of fluid on the lungs here. If given, go slowly and watch.' : 'Small risks: a reaction, too much fluid, and antibodies that make the next match harder.', ...(under ? [] : [`Nothing to gain that trials could show above ${line}.`])] },
        ask: { for: [grey ? 'In the largest trial, giving blood under 10 looked a little better, but the difference could be chance.' : lone ? 'A fast heart, low pressure or breathlessness has many causes. An examination sorts them.' : 'Right when the number alone can’t decide.'], against: [key === 'ask' ? 'It takes a call, and the decision waits until it is made.' : urgent ? 'Too slow while there may be bleeding.' : 'The number and the signs already point one way.'] },
        urgent: { for: [urgent ? 'Finds and stops the cause while there is time.' : 'Right if bleeding is suspected.'], against: [urgent ? 'Pulls the team away from other patients.' : 'No sign of bleeding, so it would be a false alarm.'] },
        find: { for: [off.give ? 'Respects the person’s choice, and treats what can be treated.' : 'Treating low iron can avoid the next transfusion.'], against: [off.give ? 'Slower than blood. Needs a specialist today.' : urgent ? 'Too slow while there may be bleeding.' : 'Takes days to weeks to work.'] }
      },
      next: {
        wait: [['Repeat the blood count tomorrow at 6 am', 'Lab order, drafted'], ['Look for a slow bleed: ask about the stool, feel the belly, and review the clot-prevention injection', 'Ward doctor, on this round'], ['Stop the blood tests nobody needs: each one takes blood too', 'Ward doctor, on this round'], ['Send iron tests with the same sample', 'Lab order, drafted'], ['Call sooner for a fast heart, black stool, chest pain or dizziness', 'Bedside nurse']],
        give: [...(f['blood sample ready'] === 1 ? [] : [['Send a sample to the blood bank to find a match', 'Bedside nurse, now']]), ['Explain why, and ask for consent', 'Ward doctor'], ['Request blood. How much is for you to complete', 'Ward doctor'], ['Count again before giving any more', f['heart failure or weak kidneys'] === 1 ? 'Ward doctor. Go slowly, and check breathing' : 'Ward doctor']],
        ask: [['Examine the patient: pulse, pressure lying and standing, and any sign of bleeding', 'Ward doctor, now'], [grey ? 'Agree a line for this patient with the heart team or the senior doctor, and write it down' : 'Call the senior doctor with the findings', 'Ward doctor, this morning'], ...(f['blood sample ready'] === 1 ? [] : [['Send a match sample, so that blood isn’t delayed if the answer is yes', 'Bedside nurse']]), ['Repeat the blood count today', 'Lab order, drafted']],
        urgent: [['Examine the patient, and call the senior doctor', 'Ward doctor, now'], ['Send a match sample and ask the blood bank to get ready', 'Bedside nurse, now'], ['Call the team who can find and stop bleeding', 'Ward doctor'], ['Readings every 15 minutes', 'Bedside nurse']],
        find: [['Talk in private about what is and isn’t acceptable, and write it down', 'Ward doctor, today'], ['Ask the blood specialist about treatment without transfusion', 'Ward doctor, today'], ['Send iron, B12 and folate. Use the smallest tubes', 'Lab order, drafted']]
      },
      words: {
        Doctor: `Hemoglobin ${h}, was ${before}. The line for this patient is ${line} ${why}. ${bleeding ? 'Signs of bleeding.' : 'No sign of bleeding.'} ${signs.length ? `There is ${signs.join(' and ')}.` : 'No symptoms at rest.'} ${{ wait: 'This supports waiting, with a repeat count in the morning and a look for the cause.', give: 'This supports giving blood, then counting again.', ask: grey ? 'Trials do not settle this range after a heart attack. It needs a senior decision.' : 'The number does not call for blood. Examine, then decide with a senior.', urgent: 'This needs someone at the bedside now.', find: 'The patient declines blood, so this needs a plan without it.' }[key]}`,
        Patient: { wait: 'Your blood count is lower than normal, but your body is coping well. Blood from a donor has small risks, so we would rather wait and check again in the morning. Tell us if you feel dizzy, breathless or have chest pain.', give: 'Your blood count is low enough that we think blood from a donor would help. There are small risks, and we will go through them with you first.', ask: 'Your blood count is low. Before we decide about blood from a donor, a doctor will examine you and talk with a senior colleague.', urgent: 'We are worried that you may be losing blood. Someone senior is coming to see you now.', find: 'You have told us that you do not want blood. We respect that, and we will use other treatments to help your body make its own.' }[key],
        'Blood bank': key === 'give' || key === 'urgent' ? `${p.last}, record ${p.mrn}. Hemoglobin ${h}. Reason: ${urgent ? 'possible bleeding' : `under ${line} ${why}`}. Match sample: ${f['blood sample ready'] === 1 ? 'in the lab' : 'not sent yet'}.` : key === 'ask' ? `${p.last}, record ${p.mrn}. No blood is requested yet. A decision is expected this morning.` : 'Nothing is needed for this patient today.'
      }
    }
  }
  return { decide, lineFor }
}
if (typeof module !== 'undefined') module.exports = Logic
