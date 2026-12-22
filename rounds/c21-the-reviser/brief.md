# C21 — THE REVISER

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
