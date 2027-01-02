/* A kidney at 2 am: take it for this patient, or wait for a better one?

   A small model that can be read line by line. It follows 100 people like this one for 10 years, month by month, twice:
   once if they take this kidney, once if they wait for the next good one. Three things can happen: alive with a working kidney, alive on dialysis, or dead.

   EVERY NUMBER IN `RATES` IS MADE UP. Only the directions come from studies: waiting on dialysis is dangerous, more so with age, diabetes and years on it;
   a higher donor score means a shorter-lived kidney; a hard match means few offers; and most people over 50 did better taking a high-score kidney than waiting.
   A hospital would replace these with rates from its own patients before anyone relied on the answer. */
const Logic = (E, D) => {
  const RATES = {
    dialysis_death: 0.035, per_year_of_age: 1.035, diabetes: 1.5, per_year_on_dialysis: 1.03,     // a year, for someone aged 50
    transplant_death: 0.45, first_year_extra: 0.02, first_year_extra_high_score: 0.02,            // share of the dialysis risk, then added risk in year one
    graft_loss: 0.01, graft_loss_per_point: 0.0004, graft_loss_long_ice: 0.01,                     // a year. Points are the donor score
    next_offer: 0.18, next_score: 40,                                                              // chance a year of a good offer, and that kidney's donor score
    fewest_offers: 0.12,                                                                           // hard-to-match patients get some priority, so never fewer than this share
    living_offer: 0.8, living_score: 10                                                            // the same, when a living donor is close
  }
  const MONTHS = 120

  function outlook(f, take) {
    const death = Math.min(.5, RATES.dialysis_death * RATES.per_year_of_age ** (f.age - 50) * (f.diabetes === 1 ? RATES.diabetes : 1)), living = f['living donor close'] === 1
    const easy = Math.max(RATES.fewest_offers, 1 - f['hard to match'] / 100), rate = living ? RATES.living_offer : RATES.next_offer * easy, nextScore = living ? RATES.living_score : RATES.next_score
    const lossOf = (score, ice) => RATES.graft_loss + RATES.graft_loss_per_point * score + (ice > 24 ? RATES.graft_loss_long_ice : 0), extra = score => (RATES.first_year_extra + (score > 85 ? RATES.first_year_extra_high_score : 0)) / 12
    let kidney = take ? 1 : 0, wait = take ? 0 : 1, back = 0, dead = 0, newKidney = 0
    for (let m = 0; m < MONTHS; m++) {
      const d = death * RATES.per_year_on_dialysis ** (f['years on dialysis'] + m / 12) / 12, t = d * RATES.transplant_death, L = lossOf(f['donor score'], f['hours on ice']) / 12, L2 = lossOf(nextScore, 12) / 12, offer = rate / 12
      const k1 = kidney * (t + (m < 12 ? extra(f['donor score']) : 0)), g1 = kidney * L, k2 = newKidney * t, g2 = newKidney * L2, w1 = wait * d, o = wait * offer, b = back * d
      kidney -= k1 + g1; newKidney += o * (1 - extra(nextScore) * 12) - k2 - g2; wait -= w1 + o; back += g1 + g2 - b; dead += k1 + k2 + w1 + b + o * extra(nextScore) * 12
    }
    return { kidney: kidney + newKidney, dialysis: wait + back, dead }
  }

  function decide(f, p, off) {
    const A = outlook(f, true), W = outlook(f, false), n = x => Math.round(100 * x), minds = f['how much dialysis is minded']
    const w = E.weigh({ accept: { dead: A.dead, dialysis: A.dialysis }, wait: { dead: W.dead, dialysis: W.dialysis } }, { dead: 100, dialysis: minds }), gap = w.burden.wait - w.burden.accept, close = Math.abs(gap) < 3
    const barred = off.accept, asked = f['ill today'] == null, high = f['donor score'] > 85, consent = f['agreed to higher-score kidneys']
    let key = barred ? 'wait' : close ? 'more' : gap > 0 ? 'accept' : 'wait'
    if (off[key]) key = 'wait'
    const head = barred ? { 1: 'This kidney can’t go to this patient' }[1] : key === 'accept' ? (asked || high && consent == null ? 'Waiting costs more. Call the patient' : 'Waiting costs more than this kidney does') : key === 'more' ? 'Too close to call. Get one more number' : 'This one can wait for a better kidney'
    const say = barred ? barred : key === 'more' ? `Taking it or waiting comes out almost the same. The pump numbers, or a look at the kidney, could settle it.` : `In a made-up model, about ${n(A.kidney)} of 100 people like this are alive with a working kidney in 10 years if they take it, and ${n(W.kidney)} if they wait. Dead by then: ${n(A.dead)} and ${n(W.dead)}.`
    return {
      key, head, say, tone: barred || key === 'wait' ? 'wait' : 'now', rank: 0, chip: D.options[key].name, short: '', working: [100, 10, n(A.kidney), n(W.kidney), n(A.dead), n(W.dead), n(A.dialysis), n(W.dialysis), 85, 12], A, W, gap,
      settled: barred || key === 'wait' ? ['ill today', 'agreed to higher-score kidneys'] : high ? [] : ['agreed to higher-score kidneys'],
      pic: { type: 'bars', title: 'Alive with a working kidney in 10 years, of 100 people like this', rows: [{ name: 'Take this kidney', v: n(A.kidney), on: gap > 0 && !barred }, { name: 'Wait for the next good one', v: n(W.kidney), on: gap <= 0 || !!barred }], note: `Dead by then: about ${n(A.dead)} if they take it, ${n(W.dead)} if they wait. These numbers are made up, to show how the tool would work.` },
      checks: [
        ['Can it go to this patient?', barred ? 'hot' : asked ? 'ask' : 'ok', barred ? barred : asked ? 'Blood group and antibodies fit. Nobody has asked if they are well tonight.' : 'Blood group and antibodies fit, and they are well tonight.'],
        ['The kidney', high ? 'hot' : 'ok', `Donor score ${f['donor score']} of 100${high ? '. Over 85 means a shorter life for the kidney, on average' : ''}. About ${f['hours on ice']} hours on ice.`],
        ['The wait', f['years on dialysis'] >= 3 || f['hard to match'] >= 80 ? 'hot' : 'ok', `${f['years on dialysis']} years on dialysis.${f['living donor close'] === 1 ? ' A living donor is being tested.' : ''}${f['hard to match'] >= 80 ? ` ${f['hard to match']}% of donors don’t match, so offers are rare.` : ''}`],
        ['The risk of waiting', f.age >= 55 || f.diabetes === 1 ? 'hot' : 'ok', `Age ${f.age}${f.diabetes === 1 ? ', with diabetes' : ''}. ${n(W.dead)} of 100 dead in 10 years if they wait, in this made-up model.`],
        ['What this person minds', 'ok', `Dialysis is rated ${minds} of 100, where 100 is as bad as dying.`]
      ],
      options: {
        accept: { for: [barred ? 'Nothing. A safety rule stops this.' : gap > 0 ? 'More years alive with a working kidney, for someone like this.' : 'Off dialysis tonight.', ...(f['hard to match'] >= 80 && !barred ? ['The next match could be years away.'] : []), ...(high && f.age >= 50 && !barred ? ['In a large US study, people over 50 gained most from taking a kidney like this.'] : [])], against: [high ? 'The first year is riskier, and the kidney may not last as long.' : 'Every transplant carries early risk.', ...(f['hours on ice'] > 24 ? ['Over 24 hours on ice: it may be slow to start.'] : [])] },
        wait: { for: [gap <= 0 || barred ? f['living donor close'] === 1 ? 'A living donor is close, and that kidney usually lasts longest.' : 'A better kidney is likely to come, and this person can afford the time.' : 'A younger kidney may last longer, if it comes.'], against: ['In the US, many people died waiting after several kidneys had been turned down for them.', ...(f.diabetes === 1 || f.age >= 55 ? ['Dialysis is harder on older people and people with diabetes.'] : [])] },
        more: { for: ['The pump, or a second look, can show a kidney that is better or worse than its score.'], against: ['Each hour on ice counts, and the offer runs out at 3 am.'] }
      },
      next: {
        accept: [...(asked ? [['Call the patient: any fever, infection or new illness?', 'Transplant coordinator, now']] : []), ...(high && consent !== 1 ? [['Explain what a higher-score kidney means, and ask if they agree', 'Transplant doctor, on the phone']] : []), ['Say yes to the organ desk, before 3 am', 'Transplant doctor'], ['Final crossmatch, and a bed', 'Transplant coordinator'], ['Nothing more to eat, and come in now', 'The patient']],
        wait: [['Say no to the organ desk, with the reason, so the next patient is called', 'Transplant doctor, before 3 am'], ['Tell the patient that an offer came, and why it was turned down', 'Transplant coordinator, in the morning'], ['Look at how many offers this patient has had turned down', 'Team meeting, this month']],
        more: [['Ask for the pump numbers and a photo', 'Organ desk, now'], ['Call the patient, so that no time is lost if the answer is yes', 'Transplant coordinator, now'], ['Decide again at 2:30 am', 'Transplant doctor']]
      },
      words: {
        Doctor: `${p.last}, ${f.age}, ${f['years on dialysis']} years on dialysis${f.diabetes === 1 ? ', diabetes' : ''}. Donor score ${f['donor score']}, about ${f['hours on ice']} hours on ice. ${barred ? barred : `In this made-up model, ${n(A.kidney)} of 100 alive with a working kidney in 10 years if accepted, ${n(W.kidney)} if declined. ${{ accept: 'This leans towards taking it.', wait: 'This leans towards waiting.', more: 'This is a close call.' }[key]}`}`,
        Patient: barred ? 'A kidney was offered tonight, but it isn’t right for you. You keep your place on the list.' : key === 'accept' ? `A kidney has been offered for you. ${high ? 'It comes from an older donor, so it may not last as long as some. But waiting on dialysis has its own dangers, and for someone like you we think that taking it may be the better choice.' : 'It looks like a good kidney for you.'}${asked ? ' Do you feel well tonight?' : ''} Would you like to talk it through?` : key === 'more' ? 'A kidney has been offered for you. We are checking a few more things about it. Please stay by the phone, and don’t eat anything for now.' : 'A kidney was offered tonight. We think that a better one for you is likely to come, and that you are well enough to wait for it. We will explain it all tomorrow, and you can tell us what you think.',
        'Organ desk': barred ? `Declined for ${p.last}. Reason: ${barred}` : { accept: `Provisional yes for ${p.last}, until we have spoken with the patient and seen the final crossmatch.`, wait: `Declined for ${p.last}. Reason: donor score against expected wait.`, more: `Please send pump numbers and a photo for ${p.last}. Answer by 2:30 am.` }[key]
      }
    }
  }
  return { decide, outlook, RATES }
}
if (typeof module !== 'undefined') module.exports = Logic
