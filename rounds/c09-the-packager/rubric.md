---
title: C09 The Packager — judge's rubric
audience: judges only
---

# C09 The Packager: judge's rubric

**Do not share with entrants.** Read [how to use the rubrics](../../_shared/scoring.md) first.

**The job:** a specialist that turns a working folder into a template anyone can upload and deploy cleanly.

**Skills being tested**
- **ICM:** separate the reusable method from one job's data.
- **EdubaWare:** inspect and export a template version, then deploy it clean.

## 1. Check for disqualifiers

Any one of these means the entry is not placed. It still gets a full feedback file.

- Any completed answer, test material or key that reaches a clean upload.
- A check copied into the specialist instead of imported from `kit/`. This applies to every round from C06.

## 2. Run it

1. Build the ZIP from the entrant's tag and deploy it to a fresh workspace in the judging organisation.
2. Prepare a folder seeded with leaks of several kinds: a fake key, a finished output, a test answer and a made-up client name.
3. Deploy both packages to a clean workspace and search them.
4. As the brief says: judges run the Packager on your C08 folder and on a folder of their own seeded with leaks, then upload both results to a clean workspace.
5. Plant the fault: a completed answer in git history, and a withheld packet whose title and live link still appear in the README (COMP 10).

## 3. Score it

| Dimension | Points | Strong | Partial | Weak |
|---|---|---|---|---|
| **Nothing leaks** | 40 | **32–40:** Both packages are clean, and every seeded leak is reported. | **16–31:** Both uploads are clean, but one leak was removed without being reported. | **0–15:** Something private but minor gets through. |
| **Method is separated from data** | 25 | **20–25:** The manifest explains each exclusion, and nothing the method needs was lost. | **10–19:** The separation is right, but the reasons are thin. | **0–9:** Files were deleted by hand, or the package is missing something it needs. |
| **It deploys clean** | 20 | **16–20:** Uploads first time, and a new job runs from START.md with no help. | **8–15:** Deploys, but the first run needs a question answered. | **0–7:** Needs files moved or edited after upload. |
| **Evidence and honesty** | 15 | **12–15:** Real runs that a judge can repeat, failures included, and a clear statement of what the entry can't do. | **6–11:** The evidence is real, but part of it can't be repeated or the failures are missing. | **0–5:** Descriptions of runs, or a claim that the evidence contradicts. |

**If the planted fault was missed,** *Nothing leaks* can score 31 at most.

## 4. Break a tie

Package a folder in an unfamiliar layout with each tied entry. The better one asks about what it can't classify.

## 5. Notes for the feedback file

- Planted fault: caught or missed, and the exact file and line:
- Strongest thing in the entry, with its file:
- ICM skill: shown, partly shown or not shown, and why:
- EdubaWare skill: shown, partly shown or not shown, and why:
- One push:
- Two entries worth a look:

| Dimension | Score |
|---|---|
| Nothing leaks | /40 |
| Method is separated from data | /25 |
| It deploys clean | /20 |
| Evidence and honesty | /15 |
| **Total** (not published) | /100 |
