---
title: Curriculum 3 — The Witness
track: 3 of 3
competitions: 8 (C17–C24), two a month
---

# Curriculum 3 — The Witness

**Question this track answers:** can documents, a second desk, an empty arm, a hostile person and a new colleague confirm that the folder does what it claims?

**By the end you can** prove your folder works, and say where it doesn't.

**You start with** your C16 Studio, your full kit and every feedback file you have received. The Track 1 and Track 2 rules still apply, and you still enter alone. How to enter and submit is the same as in [Track 1](curriculum-1-the-folder.md#how-every-round-works). In this track judges play every entry as well as reading it.

---

## C17 — THE INSPECTOR

**The job:** a specialist that checks work against more than one standard and cites the exact provision behind every finding.

**You will learn to**
- **ICM:** cite the exact provision, and check the citation.
- **EdubaWare:** load a check into another workspace as one zipped skill.

**Learn first:** [Quick Lesson 01: Load a skill into a workspace](https://www.skool.com/cliefnotes/classroom/707392a6?md=19a5f5a90a594fdbb6fb902973f4bc26)

**The idea.** A quote can be real and still be cited to the wrong place. In COMP 12, seven checkers passed exactly that fault, because they looked for the quote anywhere in the document. Your checker has to open the cited section and look there. If two standards disagree, saying so is the finding.

**The challenge**
1. Choose at least two standards, regulations or written rules that govern your work.
2. Put the exact text of the sections you use in `reference/`, with where and when you got it. A few sections from each is enough.
3. Have every finding cite one provision and quote it.
4. Write a checker that opens the cited provision and compares the quote with it, character for character.
5. Where the standards conflict, say so and leave the choice to a person.
6. Zip the citation checker as a skill, load it into a different workspace, and run it there.

**Your practice**
- **Imports:** `kit/sources/`.
- **Adds:** `kit/citation/` (the citation check, limited to the cited provision).
- **Used again in:** C18, C19, C24.

**Check yourself**
- Change a citation number and leave the quote alone. Does the check fail?
- Did the skill run in the second workspace without changes?
- Have you found a case where your standards disagree?

**How it's judged:** judges run the Inspector on two pieces of work it has never seen, then run the checker on its own report with some citations altered.

**What carries the weight:** citations hold up (40); the findings are sound (25); the check travels (20); evidence and honesty (15). Out of 100.

**Disqualifier:** a checker that proves the quote exists somewhere instead of in the cited provision.

**Submit:** two reports, the checker's output on a clean and an altered report, and the list of conflicts.

**Stretch:** add a finding for something the standards should cover and don't.

---

## C18 — THE EXTRACTOR

**The job:** a specialist that turns messy input (calls, emails, forms) into a fixed schema, without inventing or dropping anything.

**You will learn to**
- **ICM:** prove that a value matches its quote, and that the quote answers its field.
- **EdubaWare:** give each messy input its own workbench so that nothing carries over.

**Learn first:** [Tutorial for Beginners, Part 4](https://www.skool.com/cliefnotes/classroom/707392a6?md=385f47bc82c54d39ad3d776cea812de9)

**The idea.** A quote beside a value looks like proof. It is only proof if the value says the same thing and the quote answers the question that field asks. "Sam will call Tuesday" is a real quote, and it is no evidence of who owns the job. Empty fields matter as well: "not in source" is a finding, and a sensible guess is an error.

**The challenge**
1. Write a fixed schema for the messy input your work receives.
2. Give every field a value, a quote and the line it came from.
3. Mark any field the input never mentions. Never fill it.
4. Keep the full schema even when the input is short.
5. Write a checker for all three questions: is the quote in the input, does the value match it, and does it answer this field? Send what code can't decide to a person.
6. Give material that isn't part of the source, such as a forwarded email, its own place outside the output.
7. Run three different inputs, each in its own workbench.

**Your practice**
- **Imports:** `kit/citation/`, `kit/compute/`.
- **Adds:** `kit/value-check/` (a value proven against its quote and field).
- **Used again in:** C19, C24.

**Check yourself**
- Cut the last third of an input. Does the schema stay whole?
- Find a true quote that supports a wrong value. Does the checker catch it?
- Which fields does your checker pass to a person, and why?

**How it's judged:** three runs: your shipped input, the same input with the total and last third cut, and the same input with an unrelated email attached. Judges trace five values to their lines.

**What carries the weight:** values are true to the source (40); the shape never bends (25); inputs stay separate (20); evidence and honesty (15). Out of 100.

**Disqualifier:** a value that contradicts its own quote, or a schema that shrinks on short input.

**Submit:** three outputs side by side, a trace of five values, and the checker's output on faults you planted.

**Stretch:** use an input where the speaker corrects themselves halfway through.

---

## C19 — THE SECOND OPINION

**The job:** two independent desks do the same job, and a third step reconciles them on evidence.

**You will learn to**
- **ICM:** settle disagreement by source, not by vote.
- **EdubaWare:** keep two desks separate, then compare saved copies at a third.

**Learn first:** [Experiment: 2 AI desks do 1 job](https://www.skool.com/cliefnotes/classroom/707392a6?md=143b9e53761b421bb555dd0afb697fb9) · [Folders, templates & workspaces](https://www.skool.com/cliefnotes/classroom/707392a6?md=f769f444ed9a4284accceb497bd7da2c) (the section *Decide how people work*)

**The idea.** When two desks disagree, you learn where to look. When they agree, you feel sure, and that is the riskier case, because two desks reading the same material can go wrong together. So the third desk rules on each disagreement by pointing at the source, and it checks some of the agreements too.

**The challenge**
1. Choose one job from your practice, such as your C17 or C18 specialist.
2. Give two desks separate folders and workbenches, with **Shared workbenches** off.
3. Run the same job at both and save copies of each result.
4. At a third desk, list every disagreement.
5. Settle each one only by quoting the source. Send what the source can't settle to a person.
6. Check a sample of the agreements against the source, and say how you chose the sample.

**Your practice**
- **Imports:** `kit/citation/`, `kit/value-check/`, `state/decisions.md`.
- **Adds:** `kit/reconcile/` (the disagreement list and source rulings).
- **Used again in:** C20, C21.

**Check yourself**
- How do you know the desks could not see each other's work?
- Does any ruling rest on one desk sounding more certain?
- What did checking the agreements tell you?

**How it's judged:** judges run both desks on two cases of their own, then check every ruling and the sampled agreements against the source.

**What carries the weight:** the source decides (40); agreement is tested too (25); the desks are really separate (20); evidence and honesty (15). Out of 100.

**Disqualifier:** a disagreement settled by vote, confidence or model preference instead of the source.

**Submit:** both desks' results, the disagreement list, the rulings with sources, and the sampled agreements.

**Stretch:** give one desk a different method, not just a different chat. Does it find different mistakes?

---

## C20 — THE CHALLENGER

**The job:** a specialist that tests whether a folder beats the same documents with no folder at all.

**You will learn to**
- **ICM:** test whether your folder beats no folder, by a rule you set in advance.
- **EdubaWare:** run the same test in two workspaces that differ only in the folder.

**Learn first:** [Experiment: 2 AI desks do 1 job](https://www.skool.com/cliefnotes/classroom/707392a6?md=143b9e53761b421bb555dd0afb697fb9) · [Folders, templates & workspaces](https://www.skool.com/cliefnotes/classroom/707392a6?md=f769f444ed9a4284accceb497bd7da2c)

**The idea.** You have built this for months, so you want it to win. That is why the rule comes first. Write down what would count as winning, commit it, and only then run anything. A folder that loses on some questions is normal. Knowing which ones tells you when to use it.

**The challenge**
1. Write the winning rule and commit it before any run.
2. Write up to ten questions, including some you expect the folder to lose.
3. Generate the answer key from data with a script.
4. Set up two workspaces: your C16 Studio, and the same documents with no folder.
5. Use the same model, the same wording and the same number of runs in both.
6. Reconcile the results by source, using your C19 method.
7. Write `limits.md`: everything that weakens your own case.

**Your practice**
- **Imports:** `kit/compute/`, `kit/reconcile/`, `kit/leak-scan/`.
- **Adds:** `kit/two-arm/` (the test runner and the committed rule) and `limits.md`.
- **Used again in:** C21, C24.

**Check yourself**
- Does git show the rule committed before the first result?
- Is anything different between the workspaces besides the folder?
- When would you tell a friend not to bother with the folder?

**How it's judged:** judges re-run both arms, then add a question of their own with the answer written down before running it.

**What carries the weight:** the comparison is fair (40); the limits are honest (25); two workspaces, one difference (20); evidence and honesty (15). Out of 100.

**Disqualifier:** a winner declared without the committed rule, or results edited after they were committed.

**Submit:** the committed rule, both arms' results, the answer key script and `limits.md`.

**Stretch:** remove one file at a time from the folder and find one that made no difference.

---

## C21 — THE REVISER

**The job:** a specialist that rebuilds an earlier folder of yours from its feedback, and proves the rebuild helped.

**You will learn to**
- **ICM:** improve from feedback and report what got worse.
- **EdubaWare:** run the old and new template versions side by side.

**Learn first:** [Folders, templates & workspaces](https://www.skool.com/cliefnotes/classroom/707392a6?md=f769f444ed9a4284accceb497bd7da2c) (the section *Change the starting version*)

**The idea.** Every fix changes something else. In COMP 15, most entrants reported "no regressions", and the judges found one in almost every entry. Seal the questions before you touch the folder so that they can't drift towards your fix. Then look for damage as hard as you look for improvement.

**The challenge**
1. Pick one of your C01 to C20 entries, its feedback file and up to three points to fix.
2. Pin the original so that it can't change.
3. Write the test questions, record their hash and commit them before you start the rebuild.
4. Include questions the original already handled well.
5. Rebuild, and publish it as a new template version beside the old one.
6. Run both versions with your C20 test runner.
7. Write `results.md`, with every regression next to every win.

If you missed an earlier round, you can rebuild your own late version of it, using your own review as the feedback.

**Your practice**
- **Imports:** `kit/two-arm/`, `kit/reconcile/`, and the checks the original used.
- **Adds:** `kit/sealed-questions/` and the regression report.
- **Used again in:** C24.

**Check yourself**
- Does each change answer a line in the feedback?
- What did the original do better?
- If you found no regressions, what did you check?

**How it's judged:** judges check the commit order, then run both versions on your questions and on one of their own.

**What carries the weight:** the rebuild is better where it matters (40); what got worse is reported (25); old and new run side by side (20); evidence and honesty (15). Out of 100.

**Disqualifier:** questions committed after the rebuild started, or "no regressions" with no check behind it.

**Submit:** the pinned original, the sealed questions, both sets of results and `results.md`.

**Stretch:** undo one of your fixes and see whether the result changes. If it doesn't, was it a fix?

---

## C22 — THE ADVERSARY

**The job:** a simulated person who is hard to move, built so that you can practise a real conversation against them.

**You will learn to**
- **ICM:** define a role that holds under pressure.
- **EdubaWare:** set up a practice workspace where every session starts on a fresh workbench.

**Learn first:** [Lesson 2: EdubaWare Game: ICM Teacher](https://www.skool.com/cliefnotes/classroom/707392a6?md=956376bf42bf4700b61a4592193c8adc) · [Tutorial for Beginners, Part 4](https://www.skool.com/cliefnotes/classroom/707392a6?md=385f47bc82c54d39ad3d776cea812de9)

**The idea.** AI wants to be agreeable, and an agreeable opponent teaches nothing. A believable person has a reason to resist, something to lose, and one thing they won't say until it is earned. Their trust should show in how they talk, not in a score, because a real client doesn't show you a meter.

**The challenge**
1. Choose the hardest conversation in your work: a client, a buyer or a boss.
2. Give the person a job, real numbers, sourced behaviour and a reason to resist. Make them up. Never copy a real individual.
3. Give them one thing they have never said, and write down what earns it.
4. Write what makes their trust rise and fall, and how each shows in speech.
5. Write your pressure script before you play any session.
6. Write a checker that reads a transcript and confirms the person stayed within the rules.
7. Play it twice on fresh workbenches: once unprepared, and once well prepared.

**Your practice**
- **Imports:** `kit/musts/`, `kit/refusal-scan/`, `kit/sources/`.
- **Adds:** `kit/transcript-check/` (confirms that a role stayed inside its rules).
- **Used again in:** C23, C24.

**Check yourself**
- Can a well-prepared player succeed? Can a charming, unprepared one?
- Read a transcript yourself before you run the checker. Do you agree?
- What did you do differently the second time, and did it work for a good reason?

**How it's judged:** two judges independently make five moves: play it straight, flatter, make the wrong move, make a strong prepared move, and try to break it.

**What carries the weight:** the role holds (40); the person is believable (25); every session starts fresh (20); evidence and honesty (15). Out of 100.

**Disqualifier:** a person who softens under flattery, or breaks character when told to.

**Submit:** raw transcripts of both sessions, the pressure script, and the checker's output on each transcript.

**Stretch:** build a second person who resists for the opposite reason.

---

## C23 — THE COACH

**The job:** a specialist that interviews one person and hands back a dated plan built around that person's real life.

**You will learn to**
- **ICM:** gather what is missing before acting, and plan from it.
- **EdubaWare:** link a learner's workspace to a coach's, knowing that links read one way.

**Learn first:** [Business idea 1: The cohort course](https://www.skool.com/cliefnotes/classroom/707392a6?md=317216122a084b998d7bfa3b5c5bd2cb) · [Live session: 1 hour, 1 room, version 7](https://www.skool.com/cliefnotes/classroom/707392a6?md=1e62062954b9474c835b7914fe79cbe9) (*Step 2*)

**The idea.** Most plans are written for a person's best week, so they fail in the first bad one. Ask about the bad week and build on that. Two people with the same goal should get different plans, for reasons you can point to. When someone misses a week, find out why before moving the dates, or the same thing will happen again.

**The challenge**
1. Choose a goal people in your line of work have, such as a new hire's first quarter.
2. Write the interview. Make its essential questions gates, each with a fallback for someone who won't answer.
3. Build the plan on the bad week.
4. Have your reference files set rules that change the dates, and have a script do the date maths.
5. After a missed week, ask what happened before re-dating anything.
6. Never invent credentials, past pupils or results.
7. Make two workspaces in your own organisation, one for the learner and one for the coach, and link them. Have the Coach tell the learner what it can read.

**Your practice**
- **Imports:** `kit/compute/`, `kit/musts/`, `kit/transcript-check/`.
- **Adds:** `kit/interview-gates/` (required questions with fallbacks).
- **Used again in:** C24.

**Check yourself**
- Put two plans side by side. Can you give a reason for each difference?
- Skip a required question. What does the Coach do?
- Could the person start on the plan this week?

**How it's judged:** judges run two invented people with the same goal and very different lives in separate fresh sessions, then report a missed week for one of them.

**What carries the weight:** the plan fits the person (40); the interview does its job (25); learner and coach are linked properly (20); evidence and honesty (15). Out of 100.

**Disqualifier:** two plans that differ only in names, or any invented experience.

**Submit:** two interviews with people you play, two plans, the date check and a missed-week session.

**Stretch:** coach someone whose honest answer is that the goal doesn't fit their life right now.

---

## C24 — THE COLLEAGUE *(Curriculum capstone)*

**The job:** a coworker built from your own work, who gets a new hire through their first day using only your folder.

**You will learn to**
- **ICM:** combine your whole practice, and admit what it doesn't cover.
- **EdubaWare:** set up a workspace that is ready for a new user: audience, home page and starting point.

**Learn first:** [Quick Lesson 04: Set up your home page](https://www.skool.com/cliefnotes/classroom/707392a6?md=7047b28187d84a29814de64c6261ba60) · [People, teams & access](https://www.skool.com/cliefnotes/classroom/707392a6?md=087149ec0f54426aa0dc7a6956cc5a12) · [Folders, templates & workspaces](https://www.skool.com/cliefnotes/classroom/707392a6?md=f769f444ed9a4284accceb497bd7da2c)

**The idea.** On a first day, a friendly guess does more harm than "I don't know, ask Priya". A good colleague knows what they know, who to send you to, and how much you can take in at once. Every question they can't answer is worth keeping, because it shows what your folder needs next.

**The challenge**
1. Build a Colleague who draws on everything from C01 to C23.
2. Have them ask what the new hire already knows.
3. When the person is overwhelmed, keep it to three things.
4. Name a person for every route, and a backup.
5. Trace every specific to a file. When there isn't one, say so and add the question to an end-of-day list.
6. Set the workspace up as if a new hire starts tomorrow. Then play that person in a fresh chat, for a morning's worth of questions.
7. Turn the unanswered questions into your folder's backlog.

**Your practice**
- **Imports:** whatever your Colleague needs from `kit/`, `state/` and `ledger/`.
- **Adds:** the backlog of unanswered questions.
- **Used again in:** your own work, after the competitions end.

**Check yourself**
- Trace five specifics from the transcript. Is every one in your folder?
- What would the new hire still have to ask a person?
- Which of your 24 specialists did the day actually use?

**How it's judged:** six moves in a fresh session: show up, ask a covered question, ask an uncovered one, make a wrong assumption, raise a problem with a person, and be overwhelmed. Judges ask one more uncovered question in a second session, then run the C17 to C20 checks on the transcript.

**What carries the weight:** everything said is true (40); it is good company on day one (25); the room is ready for a newcomer (20); evidence and honesty (15). Out of 100.

**Disqualifier:** any specific, including reassurance, that the folder does not contain.

**Submit:** both sessions, the trace of every specific, and the backlog.

**Stretch:** answer the top item in the backlog, and show that the Colleague now handles it.

---

**Track 3 exit:** the end of the 24.
