# C02 — THE GATEKEEPER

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
