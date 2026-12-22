# C20 — THE CHALLENGER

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
