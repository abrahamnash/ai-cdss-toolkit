/* Leaving hospital safely: who needs a home visit, a pharmacist or a call?

   1. Is this person ready at all? Water still on the legs, a drug still going into a vein, or oxygen falling means not tomorrow.
   2. How likely is a return within 30 days? The HOSPITAL score: seven facts, 13 points. 5 is raised, 7 is high.
   3. What would bring them back? A score can't say. So each kind of help answers its own question:
      visit: the illness needs eyes on it within days, and the risk is raised
      pharmacist: the medicines changed a lot, or one of them is easy to get wrong
      call: neither, but the illness is one that often returns
   Pooled trials in heart failure back home visits most. A later trial in Ontario (PACT-HF) found no fewer returns or deaths, and the screen says that too. A phone call or a pharmacist alone has weaker evidence there, and the screen says so. */
const Logic = (E, D) => {
  const score = f => [['Hemoglobin under 12', f.hemoglobin < 12, 1], ['Leaving a cancer ward', f['cancer ward'] === 1, 2], ['Sodium under 135', f.sodium < 135, 1], ['Had a procedure', f['had a procedure'] === 1, 1], ['Came in as an emergency', f['came as an emergency'] === 1, 1],
    ['Stays in the past year', f['stays in the past year'] > 1, f['stays in the past year'] > 5 ? 5 : 2], ['Five days or more', f['days in hospital'] >= 5, 2]]

  function decide(f, p, off) {
    const S = score(f), n = S.filter(x => x[1]).reduce((a, x) => a + x[2], 0), band = n >= 7 ? 'high' : n >= 5 ? 'raised' : 'low', hf = f['main illness'] === 'Heart failure', copd = f['main illness'] === 'COPD', hot = hf || copd
    const unready = [f['water or breath not settled'] === 1 && (hf ? 'there is still water on the legs' : 'breathing is not back to usual'), f['drug into a vein today'] === 1 && 'a drug went into a vein today'].filter(Boolean)
    const alone = f['lives alone'] === 1, meds = f['medicines changed'] >= 4 || f['high-risk medicine'] === 1, mix = f['mixes up medicines'] === 1, needs = { visit: hot && (n >= 5 || alone && n >= 3), pharmacist: meds && (mix || f['medicines changed'] >= 4) || mix, call: hot || n >= 5 }
    let key = unready.length ? 'hold' : needs.visit ? 'visit' : needs.pharmacist ? 'pharmacist' : needs.call ? 'call' : 'usual'
    const also = key === 'visit' && needs.pharmacist ? ', and a pharmacist' : ''
    const head = { hold: 'Not tomorrow. Settle this first', visit: `Home visit within ${hf ? '7' : '14'} days${also}`, pharmacist: 'Pharmacist before leaving', call: 'A call in two days', usual: 'Usual follow-up is enough' }[key]
    const ill = hot ? f['main illness'] : p.problems[0], drugs = `${f['medicines changed']} ${f['medicines changed'] === 1 ? 'medicine' : 'medicines'} changed`
    const why = S.filter(x => x[1]).map(x => x[0].toLowerCase())
    const say = key === 'hold' ? `${up(unready.join(', and '))}. Going home now often means coming back.` : key === 'visit' ? `${f['main illness']}, ${n} of 13 on the return score${alone ? ', and lives alone' : ''}.` : key === 'pharmacist' ? `${drugs}${f['high-risk medicine'] === 1 ? ', one of them easy to get wrong' : ''}${mix ? ', and there have been mix-ups at home' : ''}.` : key === 'call' ? `Return score ${n} of 13, which is ${band}. Nobody has to visit, but someone should ask.` : `Return score ${n} of 13, which is low, and nothing else stands out.`
    return {
      key, head, say, tone: key === 'hold' || key === 'visit' ? 'now' : key === 'usual' ? 'wait' : '', settled: key === 'hold' ? ['mixes up medicines'] : [], quotes: p.quotes,
      chip: { hold: 'Not ready', visit: 'Home visit', pharmacist: 'Pharmacist', call: 'Phone call', usual: 'Usual care' }[key], short: key === 'hold' ? up(unready[0]) : key === 'visit' ? `${f['main illness']}, score ${n}${also ? ', and a pharmacist' : ''}` : key === 'pharmacist' ? `${f['medicines changed']} medicines changed` : key === 'call' ? `${hot ? f['main illness'] : 'Raised score'}, no other worry` : 'Nothing stands out', rank: (key === 'hold' ? 50 : { visit: 40, pharmacist: 30, call: 20, usual: 10 }[key]) + n, working: [n, 13, 5, 7, 14, 30], n, needs,
      pic: { type: 'boxes', title: 'How likely is a return within 30 days?', note: 'Low is 4 or under. Raised is 5 or 6. High is 7 or more.', rows: [{ name: `Return score: ${n} of 13, ${band}`, items: S.map(x => ({ t: `${x[0]}${x[1] ? ` +${x[2]}` : ''}`, on: x[1] })) }, { name: 'What could bring this person back', items: [['The illness flares', hot && n >= 5 || unready.length > 0], ['Medicines go wrong', meds || mix], ['Nobody notices', alone]].map(([t, on]) => ({ t, on })) }] },
      checks: [
        ['Ready to leave', unready.length ? 'hot' : 'ok', unready.length ? up(unready.join(', and ')) + '.' : 'Settled, and on tablets.'],
        ['Chance of coming back', n >= 5 ? 'hot' : 'ok', `${n} of 13, ${band}. ${why.length ? up(why.join(', ')) + '.' : ''}`],
        ['Medicines', mix || meds ? 'hot' : f['mixes up medicines'] == null ? 'ask' : 'ok', `${f['medicines changed']} changed this stay${f['high-risk medicine'] === 1 ? ', one easy to get wrong' : ''}.${mix ? ' Mix-ups at home.' : ''}`],
        ['At home', alone ? 'hot' : 'ok', alone ? 'Lives alone.' : 'Someone is there.']
      ],
      options: {
        visit: { for: [hf ? 'In heart failure trials, nurse home visits cut returns and deaths more than any other kind of help.' : copd ? 'Someone sees the breathing, the inhalers and the home.' : 'Someone sees how things really are at home.', ...(alone ? ['Nobody else is there to notice a change.'] : [])], against: [f['visits left this week'] < 1 ? 'No visits are left this week.' : `${f['visits left this week']} visits left this week, so each one has to count.`, ...(hf ? ['In a trial in ten Ontario hospitals, a package that included nurse home visits for people at high risk did not cut returns or deaths.'] : []), ...(needs.visit ? [] : ['The risk here is not high enough to put this person first.'])] },
        pharmacist: { for: [meds ? `${f['medicines changed']} changes to explain before the bag is packed.` : 'A last check of the list never hurts.', 'In one trial, a pharmacist who reviewed, explained and followed up cut returns.'], against: ['By itself, it did not cut returns in heart failure trials.'] },
        call: { for: ['Quick, and catches trouble early: weight up, no tablets, no ride to clinic.'], against: ['Weaker evidence. A call alone did not clearly cut returns in heart failure.', ...(needs.visit ? ['This person’s risk asks for more than a call.'] : [])] },
        usual: { for: [key === 'usual' ? 'Low risk, and no clear gap to fill.' : 'Leaves visits for others.'], against: [key === 'usual' ? 'The score misses things. If something feels wrong, trust that.' : hot ? `${f['main illness']} often brings people back within weeks.` : 'There is something here to fix first.'] },
        hold: { for: [unready.length ? 'Cheaper in days and distress than a second emergency.' : 'Right if something isn’t settled.'], against: [unready.length ? 'One more night in a bed that others need.' : 'Nothing in the record says to wait.'] }
      },
      next: {
        visit: [[`Book the nurse visit, within ${hf ? '7' : '14'} days`, 'Discharge nurse, today'], [hf ? 'Send a weighing scale and a weight chart home' : 'Watch the inhaler being used, and correct it', 'Ward nurse, before leaving'], ...(needs.pharmacist ? [['Go through every change with the patient, and send the list to their pharmacy', 'Ward pharmacist, before leaving']] : []), ['Clinic appointment in the letter, with date and time', 'Ward clerk']],
        pharmacist: [['Go through every change with the patient', 'Ward pharmacist, before leaving'], ['Send the new list to their own pharmacy and family doctor', 'Ward pharmacist, same day'], ['Call to check that the tablets were picked up', 'Ward pharmacist, in 2 days']],
        call: [['Call in two days, with five set questions', 'Discharge nurse'], ['If anything is worse, bring the clinic visit forward', 'Discharge nurse'], ['Clinic appointment in the letter, with date and time', 'Ward clerk']],
        usual: [['Letter to the family doctor', 'Ward doctor, on the day'], ['Say what should bring them back', 'Ward nurse, before leaving']],
        hold: [['Tell the patient and family that the date has moved, and why', 'Ward doctor, today'], [hf ? 'Weigh every morning, and set the weight to aim for' : 'Walk test on usual oxygen tomorrow', 'Ward nurse'], ['Ask this again tomorrow at 9 am', 'The tool']]
      },
      words: {
        Doctor: `${ill}, day ${f['days in hospital']}. Return score ${n} of 13 (${band})${why.length ? `: ${why.join(', ')}` : ''}. ${unready.length ? `Not settled: ${unready.join(', and ')}.` : 'Settled for discharge.'} ${key === 'visit' ? `Points to a home visit${also ? ' and a pharmacist review' : ''}.` : key === 'hold' ? 'Points to holding the discharge.' : `Points to: ${D.options[key].name.toLowerCase()}.`}`,
        Patient: { visit: 'You are well enough to go home tomorrow. The first two weeks are when people most often have to come back, so a nurse will visit you at home to check that things are going well.', pharmacist: 'You are well enough to go home tomorrow. Several of your medicines have changed, so a pharmacist will sit down with you and go through each one first.', call: 'You are well enough to go home tomorrow. A nurse will phone you in two days to ask how you are.', usual: 'You are well enough to go home tomorrow. Your family doctor will get a letter about your stay.', hold: 'We know you would like to go home. Your body isn’t quite ready, and going now could mean coming straight back. We will look again tomorrow morning.' }[key],
        'Home nurse': key === 'hold' ? `${p.last}, ${p.age}. ${ill}. No visit yet: the discharge is on hold.` : `${p.last}, ${p.age}. ${ill}. ${alone ? 'Lives alone.' : 'Lives with someone.'} ${drugs}.${p.weight ? ` Weight on leaving: ${p.weight}.` : ''} Please check ${hf ? 'weight, swelling, breathlessness and tablets' : copd ? 'breathing, inhalers and oxygen' : 'how they are managing'}.`
      }
    }
  }
  const up = s => s ? s[0].toUpperCase() + s.slice(1) : s
  const row = (f, p, r) => [[`${p.last}, ${p.first}`, `${p.age} ${p.sex}, ${p.bed}`], f['main illness'], String(f['stays in the past year']), f['lives alone'] === 1 ? 'Alone' : 'With someone', String(f['medicines changed']), `${r.n} of 13`]
  function all(Q) {
    const c = k => Q.filter(x => x.r.key === k).length, one = (n, a, b) => `${n} ${n === 1 ? a : b}`, h = Q.filter(x => x.r.key === 'hold')
    return { head: `${one(c('visit'), 'home visit', 'home visits')}, ${one(Q.filter(x => x.r.key !== 'hold' && x.r.needs.pharmacist).length, 'pharmacist review', 'pharmacist reviews')}, ${one(c('call'), 'call', 'calls')}`, say: h.length ? `And ${h.map(x => x.p.last).join(' and ')} ${h.length === 1 ? 'isn’t' : 'aren’t'} ready to leave. Start there.` : 'Everyone on the list is ready to leave.', open: Q[0].p.id }
  }
  return { decide, row, all, score }
}
if (typeof module !== 'undefined') module.exports = Logic
