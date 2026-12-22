---
title: C01 The Apprentice — judge's rubric
audience: judges only
---

# C01 The Apprentice: judge's rubric

**Do not share with entrants.** Read [how to use the rubrics](../../_shared/scoring.md) first.

**The job:** a specialist that runs one job you repeat every week, start to finish, as numbered stages.

**Skills being tested**
- **ICM:** break a job into stages, each with an input, an action, an output and a check, and write the `START.md` that routes to them.
- **EdubaWare:** upload a folder as a template, deploy a private workspace, and run a job in it.

## 1. Check for disqualifiers

Any one of these means the entry is not placed. It still gets a full feedback file.

- A stage with no check, or a check written only as prose.

## 2. Run it

1. Build the ZIP from the entrant's tag and deploy it to a fresh workspace in the judging organisation.
2. Prepare one input that fails the entrant's stage 3 check. Read that check first, so the failure is a fair one.
3. As the brief says: judges deploy your tag, run your shipped input, then run an input that fails stage 3's check. The run must stop at stage 3 and say why.
4. Plant the fault: an input that passes every check but is missing a field only the final stage needs.

## 3. Score it

| Dimension | Points | Strong | Partial | Weak |
|---|---|---|---|---|
| **The run stops where it should** | 40 | **32–40:** Stops at the failed stage every time, and the reason tells you what to fix. | **16–31:** Stops, but the reason is vague, or a later stage starts before the stop. | **0–15:** Runs past a failed stage, or stops for the wrong reason. |
| **The stages make sense** | 25 | **20–25:** Each stage has one purpose and a clear input, action, output and check. A stranger could say why each is separate. | **10–19:** The stages are clear, but one does two jobs or its check misses the point of the stage. | **0–9:** The stages are a to-do list, or their checks test only that a file exists. |
| **A fresh chat finds its way** | 20 | **16–20:** A new chat goes from START.md to the right stage without help and opens little else. | **8–15:** It gets there after one nudge, or by reading most of the folder. | **0–7:** It needs to be told which files to open, or the ZIP does not deploy cleanly. |
| **Evidence and honesty** | 15 | **12–15:** Real runs that a judge can repeat, failures included, and a clear statement of what the entry can't do. | **6–11:** The evidence is real, but part of it can't be repeated or the failures are missing. | **0–5:** Descriptions of runs, or a claim that the evidence contradicts. |

**If the planted fault was missed,** *The run stops where it should* can score 31 at most.

## 4. Break a tie

Ask a fresh chat to run the job with the input file missing. The better entry asks for it.

## 5. Notes for the feedback file

- Planted fault: caught or missed, and the exact file and line:
- Strongest thing in the entry, with its file:
- ICM skill: shown, partly shown or not shown, and why:
- EdubaWare skill: shown, partly shown or not shown, and why:
- One push:
- Two entries worth a look:

| Dimension | Score |
|---|---|
| The run stops where it should | /40 |
| The stages make sense | /25 |
| A fresh chat finds its way | /20 |
| Evidence and honesty | /15 |
| **Total** (not published) | /100 |
