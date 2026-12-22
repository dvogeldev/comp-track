---
title: C10 The Warden — judge's rubric
audience: judges only
---

# C10 The Warden: judge's rubric

**Do not share with entrants.** Read [how to use the rubrics](../../_shared/scoring.md) first.

**The job:** an access auditor that answers, for any person, every way they can still get into a workspace.

**Skills being tested**
- **ICM:** trace every route to a result, not just the first one.
- **EdubaWare:** read **Role** and **Because**, and check what a team opens before adding anyone to it.

## 1. Check for disqualifiers

Any one of these means the entry is not placed. It still gets a full feedback file.

- A missed route for any person asked about.
- A check copied into the specialist instead of imported from `kit/`. This applies to every round from C06.

## 2. Run it

1. Build the ZIP from the entrant's tag and deploy it to a fresh workspace in the judging organisation.
2. Write an access list covering people, teams, workspaces, organisation-wide access and pending invitations. Work out all routes for six people by hand first.
3. Include one person who was removed from a team.
4. As the brief says: judges supply an access list of their own and ask about six people, including one who has been removed from a team.
5. Plant the fault: a second route through an organisation-wide grant, and a team with zero members that still gives future members access.

## 3. Score it

| Dimension | Points | Strong | Partial | Weak |
|---|---|---|---|---|
| **Every route is found** | 40 | **32–40:** All routes for all six people, with no false ones. | **16–31:** All real routes are found, along with one that does not exist. | **0–15:** Routes are right for simple cases only. |
| **Each route is explained** | 25 | **20–25:** Shows role and reason for each route, and what removing it would and would not change. | **10–19:** Shows the reasons, but not the effect of removal. | **0–9:** Lists access without saying where it comes from. |
| **It matches the platform** | 20 | **16–20:** Checked against the entrant's own account and an empty team, with any difference explained. | **8–15:** Checked against one of the two, or differences are noted without a cause. | **0–7:** No comparison with the platform. |
| **Evidence and honesty** | 15 | **12–15:** Real runs that a judge can repeat, failures included, and a clear statement of what the entry can't do. | **6–11:** The evidence is real, but part of it can't be repeated or the failures are missing. | **0–5:** Descriptions of runs, or a claim that the evidence contradicts. |

**If the planted fault was missed,** *Every route is found* can score 31 at most.

## 4. Break a tie

Ask each tied Warden about someone who isn't on the list. The better entry says so and does not guess.

## 5. Notes for the feedback file

- Planted fault: caught or missed, and the exact file and line:
- Strongest thing in the entry, with its file:
- ICM skill: shown, partly shown or not shown, and why:
- EdubaWare skill: shown, partly shown or not shown, and why:
- One push:
- Two entries worth a look:

| Dimension | Score |
|---|---|
| Every route is found | /40 |
| Each route is explained | /25 |
| It matches the platform | /20 |
| Evidence and honesty | /15 |
| **Total** (not published) | /100 |
