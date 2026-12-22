# C04 — THE TUTOR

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
