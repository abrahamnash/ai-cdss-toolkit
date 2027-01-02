/* What matters: is it time for a talk about what matters to this person?

   It never predicts when someone will die, and never decides what they want. It notices that the talk is due, and that nobody has had it.
   1. Is there an illness that can't be cured?
   2. Are there signs that things are changing: emergency stays, help with daily care, weight loss, a doctor who thinks this may be the last year?
      One illness and two signs: the talk is due.
   3. Is there already a plan on file, and does it still fit?
   4. Is today a good day: is the person clear in their mind, and do they want this? */
const Logic = (E, D) => {
  const signsOf = f => [['Two or more emergency stays in 6 months', f['emergency stays in 6 months'] >= 2], ['Needs help every day', f['needs help every day'] === 1], ['Losing weight', f['losing weight'] === 1], ['Doctor thinks this may be the last year', f['doctor thinks death is possible this year'] == null ? null : f['doctor thinks death is possible this year'] === 1]]
  const month = t => ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec'][((Math.round(t) % 12) + 12) % 12]
  function decide(f, p, off) {
    const S = signsOf(f), n = S.filter(x => x[1]).length, ill = f['illness that can’t be cured'] === 1, due = ill && n >= 2, plan = f['plan on file'] === 1, old = f['changed since that plan'] === 1, clear = f['clear in mind today'] === 1, no = f['said no to this talk'] === 1
    let key = plan && !old ? 'keep' : due ? (clear ? 'talk' : 'prepare') : 'later'
    if (off[key]) key = D.fall_back.find(o => !off[o])
    const nearly = key === 'later' && ill && n === 1 && f['doctor thinks death is possible this year'] == null
    const head = no ? 'Not now. They have said no' : { talk: 'A talk is due, this week', prepare: 'A talk is due. Today isn’t the day', keep: 'There is already a plan. Use it', later: nearly ? 'One question decides this' : 'Not yet' }[key]
    const on = S.filter(x => x[1]).map(x => x[0].toLowerCase())
    const say = no ? 'Respect that. Leave the door open, and ask again another day.' : key === 'talk' ? `${n} signs of change, and ${plan ? 'the plan on file is out of date' : 'nobody has written down what matters to this person'}.` : key === 'prepare' ? 'The signs are there, but this person isn’t clear in their mind today. Find out who speaks for them.' : key === 'keep' ? 'It was made recently, and nothing big has changed. Don’t make them say it all again.' : nearly ? 'One sign so far. The doctor’s own view would be the second.' : ill ? `${n === 0 ? 'No sign' : 'One sign'} of change so far. Look again at the next stay.` : 'Nothing in the record says this is needed now.'
    const pr = p.sex === 'F' ? ['she', 'her'] : ['he', 'him']
    return {
      key, head, say, tone: nearly ? 'ask' : key === 'talk' || key === 'prepare' ? 'now' : 'wait', quotes: p.quotes, settled: key === 'keep' || no ? ['doctor thinks death is possible this year', 'someone named to speak for them'] : key === 'talk' ? ['doctor thinks death is possible this year'] : [],
      chip: D.options[key].name, short: `${n} signs of change`, rank: n, working: [n, 6, 2, 12],
      pic: { type: 'time', title: 'The past 12 months', from: -12, to: 0, marks: [...p.stays.map((t, i) => ({ at: t, kind: 'full', label: i === p.stays.length - 1 ? 'In hospital now' : month(t), key: i === p.stays.length - 1 })), ...(p.talk != null ? [{ at: p.talk, kind: 'open', up: true, label: 'Plan written', key: true }] : [])], note: `Each filled dot is a hospital stay: ${p.stays.length} in a year.${p.talk == null ? ' No talk about what matters is on file.' : ''}` },
      checks: [
        ['Illness', ill ? 'hot' : 'ok', ill ? 'Can’t be cured, and likely to get worse.' : 'No illness of this kind on the list.'],
        ['Signs of change', n >= 2 ? 'hot' : 'ok', `${n} of 4${on.length ? `: ${on.join(', ')}` : ''}.`],
        ['Plan on file', plan && !old ? 'ok' : 'hot', plan ? (old ? 'Yes, but life has changed since then.' : 'Yes, and it still fits.') : 'None.'],
        ['Clear in mind today', clear ? 'ok' : 'hot', clear ? 'Yes. Able to talk this through.' : 'No. Confused today, and that often passes.'],
        ['Who speaks for them', f['someone named to speak for them'] == null ? 'ask' : f['someone named to speak for them'] ? 'ok' : 'hot', f['someone named to speak for them'] == null ? 'Not written down.' : f['someone named to speak for them'] ? 'Named, and in the record.' : 'Nobody is named.']
      ],
      options: {
        talk: { for: [key === 'talk' ? 'Care can follow what this person wants, before a crisis decides.' : 'Few people regret being asked.', 'In one trial, patients in clinics that offered this talk were less anxious months later. Its two main goals showed no difference.'], against: [no ? 'They have said no.' : !clear ? 'Not fair to ask someone who is confused today.' : key === 'keep' ? 'They already told us. Asking again can feel like nobody listened.' : 'It takes half an hour, and can be upsetting if it comes as a surprise. Ask first.'] },
        prepare: { for: [clear ? 'Gives time to gather family.' : 'Confusion often clears in days, and the family can be found meanwhile.'], against: [clear && due ? 'Each delay makes it likelier that a crisis comes first.' : 'If things turn quickly, someone else will have to decide.'] },
        keep: { for: [plan ? 'Their own words are already on file.' : 'Right if a plan turns up from another hospital.'], against: [plan ? (old ? 'It was written for a different time.' : 'A plan nobody can find is no plan. Check that it shows on the front page.') : 'There is no plan on file.'] },
        later: { for: [due ? 'Some people aren’t ready, and that is their choice.' : 'No need to worry someone who is doing well.'], against: [due ? 'The signs are here now.' : 'Put a date on it, or it won’t happen.'] }
      },
      next: {
        talk: [[`Ask if ${pr[0]} would like this talk, and who should be there`, 'Ward doctor, today'], ['Book 30 quiet minutes, sitting down', 'Ward doctor, in the next 3 days'], ['Ask the palliative care team to join, if symptoms are hard to settle', 'Ward doctor'], ['Write the plan in their own words, on the front page of the record', 'Ward doctor, same day']],
        prepare: [['Look for causes of the confusion, and treat them', 'Ward doctor, today'], ['Find out who speaks for this person by law', 'Ward clerk and family, today'], ['Ask again each morning if the mind is clear', 'Bedside nurse'], ['If things turn quickly, call the person who speaks for them', 'Ward doctor']],
        keep: [['Read the plan, and check that today’s treatment fits it', 'Ward doctor, today'], ['Say: “We have read what you told us. Is it still right?”', 'Ward doctor'], ['Make sure that it shows on the front page', 'Ward clerk']],
        later: [[no ? 'Write down that it was offered' : 'Note when to look again', 'Ward doctor'], ['Ask this again at the next stay, or if something changes', 'The tool'], ['Leave the door open: “Tell me any time”', 'Everyone']]
      },
      words: {
        Doctor: `${p.age}-year-old, ${p.main}. ${n} of 4 signs of change${on.length ? `: ${on.join(', ')}` : ''}. ${plan ? (old ? 'The plan on file predates this.' : 'A recent plan is on file.') : 'No plan on file.'} ${clear ? 'Clear in mind today.' : 'Confused today.'} ${{ talk: 'A talk about what matters looks due during this stay.', prepare: 'A talk looks due once the confusion clears.', keep: 'This supports using the plan that is there.', later: 'No talk is needed during this stay, going by the record.' }[key]}`,
        'Opening words': { talk: 'You have been in hospital a lot lately. I would like to understand what matters most to you, so that we get this right. Would that be all right? Is there anyone you would like to have here?', prepare: 'To the family: we would like to plan the care that fits who this person is. Who knows them best, and who speaks for them when they can’t?', keep: 'I have read what you told us last time about what matters to you. Is that still how you feel?', later: no ? 'That is fine. If you ever want to talk about it, tell any of us.' : 'How do you feel things have been going these past months?' }[key]
      }
    }
  }
  return { decide, signsOf }
}
if (typeof module !== 'undefined') module.exports = Logic
