/* The asthma injection: keep it, space it out, or stop?

   The drug is one of the "biologics" that block eosinophils, a white cell that drives some asthma.
   1. Is it working? Attacks or daily steroid tablets on treatment mean no: look again at the whole plan.
   2. Is anything a reason to leave it alone: under a year well, a past attack that nearly killed, another illness the drug also treats?
   3. Well for a year, off steroid tablets, symptoms light, inhalers truly taken: then spacing out is open, and the person decides.
   It never suggests stopping outright, unless the drug itself did harm. In a trial, people who stopped had more attacks. */
const Logic = (E, D) => {
  function decide(f, p, off) {
    const well = f['months without an attack'], score = f['symptom score'], taken = f['inhaler refills'], wants = f['would like fewer injections'], tabs = f['steroid tablets every day'] === 1
    const failing = f['months on the injection'] >= 6 && (f['attacks in the past year'] >= 2 || tabs && f['attacks in the past year'] >= 1), hold = [well < 12 && `well for only ${well} ${well === 1 ? 'month' : 'months'}`, tabs && 'still on steroid tablets', score >= 1.5 && 'symptoms not controlled', f['lung function'] < 80 && 'lung function below its best', f['attack that nearly killed'] === 1 && 'an attack once nearly killed', f['another illness it treats'] === 1 && 'the injection also treats another illness'].filter(Boolean)
    const harm = f['bad reaction to the injection'] === 1, open = !hold.length && !failing, ready = open && taken >= 80 && wants === 1, ask = open && (taken == null || wants == null) && !(taken != null && taken < 80) && wants !== 0
    let key = harm ? 'stop' : failing ? 'rethink' : ready || ask ? 'space' : 'keep'
    if (off[key]) key = D.fall_back.find(o => !off[o])
    const many = hold.length, head = { keep: 'Keep it as it is', space: ask ? 'Could space out, if two things are true' : 'Spacing out is open. You and the patient decide', stop: 'Stop it, and replace it', rethink: 'It isn’t doing its job. Look again' }[key].replace('two things are', (taken == null) + (wants == null) === 1 ? 'one thing is' : 'two things are')
    const up = s => s[0].toUpperCase() + s.slice(1)
    const say = harm ? 'There was a bad reaction. The injection shouldn’t be given again until a specialist has looked at it.' : failing ? `${f['attacks in the past year']} attacks in the past year, while on the injection.` : key === 'space' ? `${well} months without an attack, no steroid tablets, and symptoms are light.` : many ? `${up(hold.slice(0, 2).join(', and '))}.` : taken < 80 ? `Well, but only ${taken}% of inhalers were picked up. The injection may be doing all the work.` : 'Well for over a year, and happy with things as they are.'
    return {
      key, head, say, tone: ask ? 'ask' : key === 'keep' ? 'wait' : key === 'space' ? '' : 'now', quotes: p.quotes, settled: many || failing || harm ? ['would like fewer injections', ...(failing ? [] : ['inhaler refills'])] : [], chip: D.options[key].name, short: many ? up(hold[0]) : `${well} months well`, rank: 0, working: [12, 80, 1.5, 32, 17, 100, 3, 73],
      pic: { type: 'time', title: `Asthma attacks, before and since the injection`, from: -24, to: f['months on the injection'], spans: [{ from: 0, to: f['months on the injection'], label: `On the injection, ${f['months on the injection']} months` }], marks: [...p.attacks.map(t => ({ at: t, kind: 'cross', label: '' })), { at: -24, kind: 'open', label: '2 years before' }, { at: 0, kind: 'open', label: 'Started', key: true }, { at: f['months on the injection'], kind: 'full', label: 'Today', key: true }], note: `Each cross is an attack that needed steroid tablets. ${p.attacks.filter(t => t < 0).length} in the two years before, ${p.attacks.filter(t => t >= 0).length} since.` },
      checks: [
        ['Attacks', failing || well < 12 ? 'hot' : 'ok', `${f['attacks in the past year']} in the past year. The last one was ${well} ${well === 1 ? 'month' : 'months'} ago.`],
        ['Steroid tablets', tabs ? 'hot' : 'ok', tabs ? 'Still taken every day.' : 'None.'],
        ['Symptoms', score >= 1.5 ? 'hot' : 'ok', `Control score ${score}. ${score >= 1.5 ? 'That is not well controlled.' : score <= .75 ? 'That is well controlled.' : 'In between.'}`],
        ['Inhalers', taken == null ? 'ask' : taken < 80 ? 'hot' : 'ok', taken == null ? 'Nobody has checked if they are being picked up.' : `${taken}% picked up.`],
        ['What this person wants', wants == null ? 'ask' : 'ok', wants == null ? 'Not asked yet.' : wants ? 'Would like fewer injections.' : 'Happy to carry on.'],
        ...(f['attack that nearly killed'] || f['another illness it treats'] ? [['Reasons to leave it', 'hot', up(hold.filter(x => /killed|another/.test(x)).join(', and ')) + '.']] : [])
      ],
      options: {
        keep: { for: [open ? 'It is working. Nobody knows yet who can safely have less.' : many ? up(hold[0]) + ', so this isn’t the time to change.' : 'Nothing else has to change today.'], against: [failing ? 'More of the same, when it isn’t working.' : harm ? 'It did harm.' : 'Injections, visits and blood tests for life, perhaps without needing them all.'] },
        space: { for: ['Fewer injections, and a way back if asthma stirs.', 'In a small trial, most people who spaced out stayed well.'], against: ['In that trial, 32 of 100 who spaced out had an attack within a year, against 17 of 100 who didn’t. It had 73 people, so that could be chance.', 'A longer gap is outside the approved schedule. Check cover before changing.', ...(open ? [] : [failing ? 'Attacks are still happening.' : many ? up(hold[0]) + '.' : 'They are content as they are.'])] },
        stop: { for: [harm ? 'It did harm.' : 'No more injections.'], against: [harm ? 'Asthma may come back, so a replacement plan is needed first.' : 'In a trial of people on it for 3 years or more, those who stopped had attacks sooner, and more symptoms.'] },
        rethink: { for: [failing ? 'Something else may be wrong: inhalers, smoke, mold, or the wrong target.' : 'Worth a look if attacks return.'], against: [failing ? 'Takes a full visit, and a team.' : 'It is working, so there is nothing to solve.'] }
      },
      next: {
        keep: [['Carry on. Ask this question again in 6 months', 'Asthma clinic'], ['If inhaled steroid is high, think about lowering that first', 'Asthma doctor'], ['Check inhaler technique', 'Asthma nurse, today']],
        space: [['Agree the signs that mean going straight back', 'Asthma doctor and patient, today'], ['Lengthen the gap by one step. The step is for you to complete', 'Asthma doctor'], ['Breathing test, symptom score and eosinophils before each next step', 'Asthma nurse, every 3 months'], ['One attack, or steroid tablets: back to the old gap at once', 'Patient calls the clinic']],
        stop: [[harm ? 'Report the reaction, and add it to the allergy list' : 'Write an attack plan that the patient can follow', 'Asthma doctor, today'], ['See again within weeks', 'Asthma clinic'], ['Plan what comes next if asthma returns', 'Asthma doctor']],
        rethink: [['Get pharmacy refill records, and watch the inhaler being used', 'Asthma nurse, today'], ['Look for smoke, mold, polyps, reflux and the wrong diagnosis', 'Asthma doctor'], ['Bring it to the team meeting: switch, or stop?', 'Severe asthma team']]
      },
      words: {
        Doctor: `Severe asthma, ${f['months on the injection']} months on the injection. Last attack ${well} ${well === 1 ? 'month' : 'months'} ago, ${f['attacks in the past year']} in the past year. ${tabs ? 'On daily steroid tablets.' : 'No steroid tablets.'} Control score ${score}, lung function ${f['lung function']}% of best, eosinophils ${f.eosinophils}. ${taken == null ? 'Inhaler refills not checked.' : `Inhaler refills ${taken}%.`} ${{ keep: 'This supports no change.', space: ask ? 'Spacing out is open once refills and wishes are known.' : 'This supports trying a longer gap, with checks.', stop: 'This supports stopping.', rethink: 'This supports a full review.' }[key]}`,
        Patient: { keep: 'The injection is helping, and we think it is best to leave it as it is for now. We will ask again in 6 months.', space: 'You have been well for a long time. Some people can stay well with a longer gap between injections. Others start to have attacks again, and then we go straight back. Would you like to try?', stop: 'The injection caused a bad reaction, so we are stopping it. We will plan what to use instead, before your asthma has a chance to come back.', rethink: 'You are still having attacks, and that isn’t good enough. Before we change the injection, we want to check your inhalers and look for anything else that could be setting your asthma off.' }[key],
        'Family doctor': `${p.last}, ${p.age}. ${{ keep: 'No change to the asthma injection.', space: 'We are discussing a longer gap between asthma injections.', stop: 'The asthma injection is being stopped after a reaction.', rethink: 'Attacks continue, so the plan is under review.' }[key]} Please call the clinic if steroid tablets are ever needed.`
      }
    }
  }
  return { decide }
}
if (typeof module !== 'undefined') module.exports = Logic
