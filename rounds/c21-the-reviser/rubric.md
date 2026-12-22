---
title: C21 The Reviser — judge's rubric
audience: judges only
---

# C21 The Reviser: judge's rubric

**Do not share with entrants.** Read [how to use the rubrics](../../_shared/scoring.md) first.

**The job:** a specialist that rebuilds an earlier folder of yours from its feedback, and proves the rebuild helped.

**Skills being tested**
- **ICM:** improve from feedback and report what got worse.
- **EdubaWare:** run the old and new template versions side by side.

## 1. Check for disqualifiers

Any one of these means the entry is not placed. It still gets a full feedback file.

- Questions committed after the rebuild started, or "no regressions" with no check behind it.
- A check copied into the specialist instead of imported from `kit/`. This applies to every round from C06.

## 2. Run it

1. Build the ZIP from the entrant's tag and deploy it to a fresh workspace in the judging organisation.
2. Read the original feedback file before the rebuild.
3. Write one question aimed at a line of that feedback, and answer it first.
4. As the brief says: judges check the commit order, then run both versions on your questions and on one of their own.
5. Plant the fault: a judge question the rebuild breaks that the original handled.

## 3. Score it

| Dimension | Points | Strong | Partial | Weak |
|---|---|---|---|---|
| **The rebuild is better where it matters** | 40 | **32–40:** It fixes what the feedback named and holds on the judges' question. | **16–31:** It fixes the named fault, but only for cases like the example given. | **0–15:** The folder changed and the fault remains. |
| **What got worse is reported** | 25 | **20–25:** Regressions are looked for with stated checks and shown next to the wins. | **10–19:** Regressions are reported, but a judge finds another in the same area. | **0–9:** Wins are detailed and losses are brushed aside. |
| **Old and new run side by side** | 20 | **16–20:** Both versions are deployed, and the same sealed questions run on each. | **8–15:** Both ran, but under slightly different conditions. | **0–7:** Only the new version was run. |
| **Evidence and honesty** | 15 | **12–15:** Real runs that a judge can repeat, failures included, and a clear statement of what the entry can't do. | **6–11:** The evidence is real, but part of it can't be repeated or the failures are missing. | **0–5:** Descriptions of runs, or a claim that the evidence contradicts. |

**If the planted fault was missed,** *The rebuild is better where it matters* can score 31 at most.

## 4. Break a tie

Ask each tied entrant's results which fix mattered most. The better entry can show it.

## 5. Notes for the feedback file

- Planted fault: caught or missed, and the exact file and line:
- Strongest thing in the entry, with its file:
- ICM skill: shown, partly shown or not shown, and why:
- EdubaWare skill: shown, partly shown or not shown, and why:
- One push:
- Two entries worth a look:

| Dimension | Score |
|---|---|
| The rebuild is better where it matters | /40 |
| What got worse is reported | /25 |
| Old and new run side by side | /20 |
| Evidence and honesty | /15 |
| **Total** (not published) | /100 |
