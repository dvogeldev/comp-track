# C17 — THE INSPECTOR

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
