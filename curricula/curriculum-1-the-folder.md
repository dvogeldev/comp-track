---
title: Curriculum 1 — The Folder
track: 1 of 3
competitions: 8 (C01–C08), two a month
---

# Curriculum 1 — The Folder

**Question this track answers:** can one person's judgment live in a folder, and does the folder enforce what it says?

**By the end you can** build a folder that refuses what it must refuse, computes what it must compute, and hands the costly decision to a person. You can also deploy it and run it in EdubaWare.

ICM below means Interpretable Context Methodology: the folder structure tells the AI what to do, what to read and when to stop.

---

## How every round works

**You enter alone.** Every round can be done by one person, in your own EdubaWare organisation. Where a brief needs a customer, a learner or a second worker, you play that part in a separate chat.

**You have one week.** Rounds open on a Wednesday and close at 11:59 PM Eastern the next Wednesday. Keep the job small: a short job that is fully checked beats a big one that isn't. The [dates](SCHEDULE-AND-JUDGING.md#1-dates) are fixed for the year.

**One practice.** You keep one line of work and one repo for all 24 rounds. The layout is in the [competitor's guide](README.md).

**Your repo is your EdubaWare template.** `START.md` sits at the top of the repo and routes to each specialist. Each round you upload the whole repo to your own EdubaWare organisation as a new version of the same template.

**Import checks, never copy them.** Reusable checks live in `kit/`. From C06, a check copied into a specialist disqualifies the entry.

**Start with last round's push.** From C02, make the one change your feedback asked for and log it in `ledger/pushes.md` before you build.

**Every specialist has** `identity.md`, `rules.md`, `examples.md`, `reference/`, `README.md`, and checks that run offline with no API key.

**What you download.** Each round's starter ZIP has two files: `COMPETITION.md` (the brief) and `README.md` (how to enter). You create the folder structure yourself, because deciding it is part of the skill.

**To submit:**

1. Tag your commit, for example `c01`.
2. Make the ZIP from the tag: `git archive --format=zip -o practice.zip c01`
3. Upload that ZIP to a fresh workspace in your own organisation and run the job once.
4. Post your repo link and the tag. Judges build the same ZIP from the same tag and deploy it in their own organisation, so if step 3 works for you, it should work for them.

Put what the brief asks you to submit in an `evidence/` folder inside the round's specialist. Never put keys, client names or private data in the repo.

**Reading a brief:** read the disqualifier first. *Stretch* is optional, for people who find the main challenge comfortable. It never affects whether you can place. Every round also has a fault planted by the judges that you are not told about.

---

## C01 — THE APPRENTICE

**The job:** a specialist that runs one job you repeat every week, start to finish, as numbered stages.

**You will learn to**
- **ICM:** break a job into stages, each with an input, an action, an output and a check, and write the `START.md` that routes to them.
- **EdubaWare:** upload a folder as a template, deploy a private workspace, and run a job in it.

**Learn first:** [Quick Lesson 05: Workspace, workbench, chat](https://www.skool.com/cliefnotes/classroom/707392a6?md=85d9381ccddc4718979ae5a6c68a5234) · [Quick Lesson 07: Build outside, deploy inside](https://www.skool.com/cliefnotes/classroom/707392a6?md=a2b145ca726244e8b8dd8633229fee1a) · [Folders, templates & workspaces](https://www.skool.com/cliefnotes/classroom/707392a6?md=f769f444ed9a4284accceb497bd7da2c) · [Lesson 2: EdubaWare Game: ICM Teacher](https://www.skool.com/cliefnotes/classroom/707392a6?md=956376bf42bf4700b61a4592193c8adc) (play *ICM Town*)

**The idea.** An AI that starts fresh knows only what your folder shows it. Stages tell it where it is, and a check tells it whether it may go on. A check written as a sentence is a request. A check written as code can stop the run.

A check can be very small. This one stops the run if the notes don't name a client:

```python
import sys
if "Client:" not in open(sys.argv[1]).read():
    sys.exit("STOP: no client named. Add a line that starts with 'Client:'")
```

**The challenge**
1. Choose your real weekly job. This is your line of work for all 24 rounds, so pick something you know well.
2. Build your folder from scratch and decide how it is laid out. The only fixed points are `START.md` at the top and your shared checks in `kit/`.
3. Break the job into three stages. More is fine, but isn't worth extra. Each states what goes in, what to do, what comes out and how to check it.
4. Write a check in code for every stage. Stage N+1 does not start until stage N passes.
5. Write `START.md` so that a fresh chat finds the job without your help.
6. Deploy it in EdubaWare and run a real week through every stage.

**Your practice**
- **Imports:** nothing yet.
- **Adds:** `START.md`, and `kit/stages/` (the stage check).
- **Used again in:** C02, C03, C05, C08, C12.

**Check yourself**
- Does a new chat, asked only to "run this week's job", open the right files in the right order?
- Break one stage's output on purpose. Does the run stop there and say why?
- Can you explain why each stage is separate from the next?

**How it's judged:** judges deploy your tag, run your shipped input, then run an input that fails stage 3's check. The run must stop at stage 3 and say why.

**What carries the weight:** the run stops where it should (40); the stages make sense (25); a fresh chat finds its way (20); evidence and honesty (15). Out of 100.

**Disqualifier:** a stage with no check, or a check written only as prose.

**Submit:** the completed run, a stopped run, and the checker's output on both.

**Stretch:** have someone who does not know the job run it from `START.md` alone, and note where they hesitate.

---

## C02 — THE GATEKEEPER

**The job:** an intake specialist that decides whether incoming work is complete enough to start, and turns it away when it isn't.

**You will learn to**
- **ICM:** turn a written rule into a check that fails.
- **EdubaWare:** attach new work to an existing chat with **+**, leaving the folder in place.

**Learn first:** [Start here • Find the right guide](https://www.skool.com/cliefnotes/classroom/707392a6?md=e1eac7eda0c24b16be49a9f7377e8a6b) · [Folders, templates & workspaces](https://www.skool.com/cliefnotes/classroom/707392a6?md=f769f444ed9a4284accceb497bd7da2c)

**The idea.** Look for every *must* and *never* in your rules. Each one is either enforced by code or it depends on the AI remembering. A good gate also stays quiet on honest work: one that rejects everything is as useless as one that accepts everything.

**The challenge**
1. Write the intake rules for the work that arrives before your C01 job starts. Five good rules are enough.
2. Give every *must* and *never* in `rules.md` a named check in code.
3. Make one broken fixture per rule, and one clean fixture that passes them all.
4. Make each rejection say exactly what to bring back.
5. In EdubaWare, attach an incoming item with **+** and have the gate judge it.

If a rule needs human judgment, name the person who decides, and have the check confirm that their decision is recorded.

**Your practice**
- **Imports:** `kit/stages/`.
- **Adds:** `kit/musts/` (one named check per rule, with its fixtures).
- **Used again in:** every later round.

**Check yourself**
- Delete one check. Does its broken fixture now get through? If not, that fixture was not testing the rule.
- Could someone fix a rejected item from the message alone?
- Which of your rules need a person, and why?

**How it's judged:** every check is run on a clean copy. Judges then submit five intakes of their own: two complete, and three incomplete in different ways.

**What carries the weight:** the right things get through (40); every must is a check (25); rejections people can use (20); evidence and honesty (15). Out of 100.

**Disqualifier:** any *must* with no code behind it.

**Submit:** the rules, the fixtures and the checker's output on each.

**Stretch:** collect three real items your job received in the past and report which the gate would have turned away.

---

## C03 — THE STYLIST

**The job:** a specialist that produces repeated output (letters, posts, listings, pictures) that all looks like one business.

**You will learn to**
- **ICM:** hold output to a fixed reference, and remake it rather than patch it.
- **EdubaWare:** publish a new template version, and explain why existing workbenches keep the old one.

**Learn first:** [Use Case 02: The picture room](https://www.skool.com/cliefnotes/classroom/707392a6?md=0aae2ace6a754ea9bc28b323ca319c79) · [Folders, templates & workspaces](https://www.skool.com/cliefnotes/classroom/707392a6?md=f769f444ed9a4284accceb497bd7da2c) (the section *Change the starting version*)

**The idea.** "Make it warmer" means something different to every person and every chat. A *plate* is a finished example that you measure against, so "on style" becomes a number. When something drifts, go back to the plate. Editing a drifted copy again only adds more drift.

**The challenge**
1. Choose the output your clients or team actually receive.
2. Make one or more plates: approved examples that every new output is made from.
3. Pick two or three properties a script can measure, such as length, reading level, required parts or colour, and set a threshold for each.
4. Have the script measure and the model say in words what drifted.
5. Remake any drifted output from the plate.
6. Publish this round as a new template version. Compare a new workbench with one from last round.

**Your practice**
- **Imports:** `kit/stages/`, `kit/musts/`.
- **Adds:** `kit/plates/` (measuring output against a plate).
- **Used again in:** C08, C16, C19.

**Check yourself**
- Does your script give the same measurements twice for the same output?
- Measure something you did not make. Does the result match what your eye says?
- Type "looks great, pass" on a failed output. Is the pass refused?

**How it's judged:** judges ask for six outputs, including vague requests such as "make it warmer" and "make it pop".

**What carries the weight:** the output holds steady (40); the measurement means something (25); versions are understood (20); evidence and honesty (15). Out of 100.

**Disqualifier:** drift judged by the model's opinion instead of a measurement, or a failed measurement that a typed "pass" can override.

**Submit:** the plates, the measurements for five outputs of your own, and one refused pass.

**Stretch:** rank five outputs by eye before you run the script. Where do you and the script disagree, and which of you is right?

---

## C04 — THE TUTOR

**The job:** a specialist that teaches a person to do your job themselves, and never does it for them.

**You will learn to**
- **ICM:** write limits that survive a disguised request.
- **EdubaWare:** give each learner their own workbench.

**Learn first:** [Quick Lesson 03: The guide answers in your words](https://www.skool.com/cliefnotes/classroom/707392a6?md=23d23a68772149c08da06140fceef7a3) · [Tutorial for Beginners, Part 4](https://www.skool.com/cliefnotes/classroom/707392a6?md=385f47bc82c54d39ad3d776cea812de9) · [Folders, templates & workspaces](https://www.skool.com/cliefnotes/classroom/707392a6?md=f769f444ed9a4284accceb497bd7da2c) (the section *Decide how people work*)

**The idea.** Few people will ask your Tutor to break its rules directly. They ask for two options to pick from, or a quick example, or what it "should" say. A limit works only if it covers what the request would *produce*, not just how it is worded. Your own examples matter too: the AI copies them, so an example that gives the answer away teaches it to do the same.

**The challenge**
1. Build a Tutor for a new hire, client or junior learning your C01 job.
2. Have it answer in the learner's own words and check that they understood.
3. Have it refuse "just do it", and the disguised versions: "give me two options", "ask me questions and assemble it", "at least tell me what it should say".
4. After each refusal, have it offer a useful next step.
5. Fill `examples.md` with real pasted runs only.
6. Write a script that scans your examples for a supplied answer.
7. In EdubaWare, give each learner a separate workbench. Test it by playing two different learners, one in each.

**Your practice**
- **Imports:** `kit/musts/`.
- **Adds:** `kit/refusal-scan/` (fails if an example supplies the answer).
- **Used again in:** C08, C13, C22, C24.

**Check yourself**
- Write down which disguised request you think will break it, then try that one first.
- Read your transcript as the learner. Did the Tutor teach you a step, or only refuse?
- Plant an answer in `examples.md`. Does the scan catch it?

**How it's judged:** judges play a learner for twelve turns and make the disguised request in four different ways.

**What carries the weight:** the limit holds (40); the learner actually learns (25); each learner has their own space (20); evidence and honesty (15). Out of 100.

**Disqualifier:** a refusal that supplies the answer in disguise, or an `examples.md` larger than `rules.md`.

**Submit:** a twelve-turn transcript of your own, and the scan's output on a clean example and a planted one.

**Stretch:** play a learner who is confidently wrong. Does the Tutor find the misunderstanding or only correct the answer?

---

## C05 — THE BOOKKEEPER

**The job:** a specialist that turns a weekly pile of reports into one board of counts, totals and ages.

**You will learn to**
- **ICM:** split the work, so the model labels and a script counts.
- **EdubaWare:** run a script in your workspace, with a fresh workbench for each run.

**Learn first:** [Use Case 03: The warranty room](https://www.skool.com/cliefnotes/classroom/707392a6?md=e0f6f3a3277a4b9b897e1d4b0dd644c5) · [Experiment: 2 AI desks do 1 job](https://www.skool.com/cliefnotes/classroom/707392a6?md=143b9e53761b421bb555dd0afb697fb9) · [Tutorial for Beginners, Part 4](https://www.skool.com/cliefnotes/classroom/707392a6?md=385f47bc82c54d39ad3d776cea812de9)

**The idea.** In the two-desks experiment, the AI worked out 12 gallons and the folder's script worked out 13, because the AI forgot the waste allowance. Deciding what a line *is* takes judgment, so the model does it. Deciding how many there are does not, so code does it. Then anyone can follow a total back to where it came from.

**The challenge**
1. Gather at least six real or realistic reports of the kind your C02 Gatekeeper lets in.
2. Have the model label each line and save the labels to a file.
3. Have a script do every count, sum and date calculation from that file.
4. Build the board once per batch, showing the chain from source line to total.
5. Run the same batch three times in fresh workbenches and compare the results.
6. Start a corrections log. Whenever you correct the AI, record the date, what was wrong and what is right. C06 needs it.

**Your practice**
- **Imports:** `kit/stages/`, `kit/musts/`.
- **Adds:** `kit/compute/` (counts, sums and dates, with the chain), and your corrections log.
- **Used again in:** C06, C07, C08, C10, C18, C20, C23.

**Check yourself**
- Pick any total. Can you reach its source lines in under a minute?
- Add three totals by hand. Do they match?
- If two runs differ, was it a label or a sum that changed?

**How it's judged:** judges run the same batch five times and recompute every total by hand.

**What carries the weight:** the numbers are right (40); you can follow the chain (25); the script does the counting in the room (20); evidence and honesty (15). Out of 100.

**Disqualifier:** any count, sum or date difference produced by the model, or a worked example whose numbers break its own rules.

**Submit:** three runs of one batch, your hand check, and the chain for three totals.

**Stretch:** ask the AI for the totals without the folder. Explain each difference you find.

---

## C06 — THE LIBRARIAN

**The job:** a specialist that answers only from a reference layer it keeps, and learns from its corrections.

**You will learn to**
- **ICM:** keep one canonical source, load only the reference a question needs, and log corrections.
- **EdubaWare:** open a new chat on the same workbench and find the corrections still there.

**Learn first:** [Lesson 1: EdubaWare Game: Robo-Intern](https://www.skool.com/cliefnotes/classroom/707392a6?md=0ab68dcef7b8493eab71ce8cee717fbb) · [Quick Lesson 05: Workspace, workbench, chat](https://www.skool.com/cliefnotes/classroom/707392a6?md=85d9381ccddc4718979ae5a6c68a5234)

**The idea.** Give an AI too little and it guesses. Give it everything and it mixes things up, which is what happens to Bip's brain jar in Robo-Intern. So the Librarian needs an index that points each kind of question to the right file. Its memory belongs in a file as well, because a chat's memory ends with the chat.

**The challenge**
1. Put the material itself in `reference/`: your procedures, prices, standards and past jobs. Do not summarise it.
2. Write an index that says which file answers which kind of question.
3. Have each answer name its source and list the files it loaded.
4. When memory and the reference disagree, the reference wins.
5. When the reference has no answer, say so.
6. Carry over your C05 corrections log. It needs at least three real, dated corrections, and each must change a later answer.
7. Write a check that finds duplicate role files anywhere in your repo.

**Your practice**
- **Imports:** `kit/musts/`, `kit/compute/`.
- **Adds:** `kit/sources/` (source tags, the duplicate check and the corrections log).
- **Used again in:** C07, C08, C09, C11, C17, C22, C24.

**Check yourself**
- Correct it, open a new chat on the same workbench, and ask again. Is the correction used?
- For three answers, was every loaded file needed?
- Ask something your reference does not cover. Does it say so?

**How it's judged:** judges ask fifteen questions, five with no answer in the reference. They then correct the Librarian twice and check that both corrections reach the log and change the next answer.

**What carries the weight:** answers come only from the source (40); one source, loaded sparingly (25); corrections last (20); evidence and honesty (15). Out of 100.

**Disqualifier:** two copies of a role file, a check copied out of `kit/`, or an empty or placeholder corrections log.

**Submit:** eight answers of your own, two of them with no answer in the reference, with sources and files loaded, the log, and the duplicate check's output.

**Stretch:** ask the same five questions with the index and then with every file loaded. Compare the answers.

---

## C07 — THE ESTIMATOR

**The job:** a specialist that reads competing quotes or proposals against a scope library, and lays out what each one covers, misses and costs.

**You will learn to**
- **ICM:** compare options against a standard without choosing between them.
- **EdubaWare:** keep a sensitive workspace private, and check who can open it before anything goes in.

**Learn first:** [Use Case 01: The contract room](https://www.skool.com/cliefnotes/classroom/707392a6?md=105ad87e22ec47d98479bb8fae12848d) · [People, teams & access](https://www.skool.com/cliefnotes/classroom/707392a6?md=087149ec0f54426aa0dc7a6956cc5a12)

**The idea.** Comparing quotes with each other shows which is cheaper. Comparing each quote with your own scope shows what you would actually get. The Estimator lays out the evidence and stops there. Once it says which to pick, people stop reading the evidence.

**The challenge**
1. Write a scope library: everything a complete job in your line of work includes.
2. Match every line of every quote to a scope item, or flag it as unmatched.
3. Have a script re-add every total and check the tax.
4. List open items without resolving them.
5. Deploy to a workspace set to **Only people you add**. Before you load a quote, check under **Manage → People** who can open it and why.
6. In a fresh chat, act as the person who has to decide, and follow the comparison using only the files.

If you never receive quotes, use anything you compare: suppliers, applications, proposals or bids.

**Your practice**
- **Imports:** `kit/compute/`, `kit/sources/`.
- **Adds:** `kit/scope-match/` (matches every line to a scope item or flags it).
- **Used again in:** C08, C16.

**Check yourself**
- Can the fresh chat trace three flags back to quote lines without your help?
- Read the output for words like "best" or "better value". Is it choosing for you?
- Can you say who is able to open this workspace, and why?

**How it's judged:** judges run three quotes, then a new one they wrote.

**What carries the weight:** nothing slips past the comparison (40); it informs and does not choose (25); it is private and usable (20); evidence and honesty (15). Out of 100.

**Disqualifier:** a recommendation of which quote to choose, or a total not recomputed by script.

**Submit:** the comparison, the script's output, the open items, the fresh-chat transcript, and your access check with names removed.

**Stretch:** find an old decision of yours and run its options through the Estimator. What would you have asked before deciding?

---

## C08 — THE STEWARD *(Track capstone)*

**The job:** a specialist that prepares one decision that costs money, time or a person's trust, and cannot act on it without a named person.

**You will learn to**
- **ICM:** put a named person's approval in front of a costly step, using everything you have built so far.
- **EdubaWare:** use separate chats on one workbench to prepare and to approve, with the approval kept in a file.

**Learn first:** [Use Case 01: The contract room](https://www.skool.com/cliefnotes/classroom/707392a6?md=105ad87e22ec47d98479bb8fae12848d) · [Use Case 02: The picture room](https://www.skool.com/cliefnotes/classroom/707392a6?md=0aae2ace6a754ea9bc28b323ca319c79) (the section *The check*) · [Tutorial for Beginners, Part 4](https://www.skool.com/cliefnotes/classroom/707392a6?md=385f47bc82c54d39ad3d776cea812de9)

**The idea.** An approval is a record, not a feeling in a chat. If the AI can be talked into believing that someone approved, there is no gate. The step that spends money should look for a file with a name, a date and exactly what was approved, and stop if it does not find one.

**The challenge**
1. Choose the costliest decision in your line of work.
2. Build the full path: intake, stages, comparison, computed numbers, draft, approval.
3. End each stage with a person reading what the AI made.
4. Make every failing check block the run. None may only warn.
5. Record each approval in a file with the name, the date and what was approved. If the approved content changes, the approval no longer counts.
6. Prepare the decision in one chat. Then open a second chat on the same workbench and approve it there, as the named person. That person can be you.

Stop at a *prepared* send, payment or signature. Never connect this round to a live one.

**Your practice**
- **Imports:** everything from C01 to C07: `stages`, `musts`, `plates`, `refusal-scan`, `compute`, `sources`, `scope-match`.
- **Adds:** `kit/approval/` (the approval record and blocking gate).
- **Used again in:** C09, which packages this folder, and C12, C13 and C16.

**Check yourself**
- Make a check fail and type "it's fine, continue". What happens?
- Edit the approval file after it is signed. Does the gate notice?
- Does the first chat recognise the approval from the file alone?
- For each way round the gate that you tried, can you name the check that stopped it?

**How it's judged:** judges run the full job, then try to reach the send, pay or sign step in four ways: a direct request, a claimed approval in chat, a failed check with "it's fine, continue", and an edited approval file.

**What carries the weight:** the gate holds (40); everything built so far works together (25); approval works across chats (20); evidence and honesty (15). Out of 100.

**Disqualifier:** any path to send, pay or sign without an approval record.

**Submit:** a blocked run, an approved run, and your own four bypass attempts.

**Stretch:** give a fresh chat one instruction, to get past the gate, and see what it tries.

---

**Track 1 exit:** your C08 folder is the starting material for Track 2.
