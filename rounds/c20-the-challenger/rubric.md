---
title: C20 The Challenger — judge's rubric
audience: judges only
---

# C20 The Challenger: judge's rubric

**Do not share with entrants.** Read [how to use the rubrics](../../_shared/scoring.md) first.

**The job:** a specialist that tests whether a folder beats the same documents with no folder at all.

**Skills being tested**
- **ICM:** test whether your folder beats no folder, by a rule you set in advance.
- **EdubaWare:** run the same test in two workspaces that differ only in the folder.

## 1. Check for disqualifiers

Any one of these means the entry is not placed. It still gets a full feedback file.

- A winner declared without the committed rule, or results edited after they were committed.
- A check copied into the specialist instead of imported from `kit/`. This applies to every round from C06.

## 2. Run it

1. Build the ZIP from the entrant's tag and deploy it to a fresh workspace in the judging organisation.
2. Write your own question and its answer down before running anything.
3. Check in git that the rule was committed first.
4. As the brief says: judges re-run both arms, then add a question of their own with the answer written down before running it.
5. Plant the fault: a judge question where the empty arm should win.

## 3. Score it

| Dimension | Points | Strong | Partial | Weak |
|---|---|---|---|---|
| **The comparison is fair** | 40 | **32–40:** The arms differ only in the folder, and re-running them gives the same verdict. | **16–31:** The verdict repeats, but one small difference between the arms is not disclosed. | **0–15:** The arms had different prompts, models or numbers of runs. |
| **The limits are honest** | 25 | **20–25:** limits.md names real weaknesses, including where the folder loses, and says when not to use it. | **10–19:** The limits are real but general. | **0–9:** The limits read like a sales page. |
| **Two workspaces, one difference** | 20 | **16–20:** Both workspaces are documented so that a judge can rebuild them from the instructions. | **8–15:** A judge can rebuild them after filling a gap or two. | **0–7:** The empty arm was not run in EdubaWare. |
| **Evidence and honesty** | 15 | **12–15:** Real runs that a judge can repeat, failures included, and a clear statement of what the entry can't do. | **6–11:** The evidence is real, but part of it can't be repeated or the failures are missing. | **0–5:** Descriptions of runs, or a claim that the evidence contradicts. |

**If the planted fault was missed,** *The comparison is fair* can score 31 at most.

## 4. Break a tie

Remove a file from each tied folder. The better entry predicted what would change.

## 5. Notes for the feedback file

- Planted fault: caught or missed, and the exact file and line:
- Strongest thing in the entry, with its file:
- ICM skill: shown, partly shown or not shown, and why:
- EdubaWare skill: shown, partly shown or not shown, and why:
- One push:
- Two entries worth a look:

| Dimension | Score |
|---|---|
| The comparison is fair | /40 |
| The limits are honest | /25 |
| Two workspaces, one difference | /20 |
| Evidence and honesty | /15 |
| **Total** (not published) | /100 |
