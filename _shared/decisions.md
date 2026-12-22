---
title: Decisions behind the 24-round series
audience: hosts and judges only
---

# Decisions

What has been settled, what is only proposed, and what is still open. Add a row when something changes. If a decision is replaced, mark the old one and point to the new one.

## The goal

Each competition builds on the skills from the one before. Participants improve their ICM (Interpretable Context Methodology), learn to use EdubaWare, and gain skills for their own projects. The rounds should be challenging and informative.

## Decided by David, December 22, 2026

| # | Decision | Where it shows |
|---|---|---|
| D01 | Entrants are Premium and VIP members, and all of them have EdubaWare. | Announcements |
| D02 | Each entrant works in their own EdubaWare organisation or workspace, as a Builder. | [Judging standard](judging-standard.md) |
| D03 | Every round has a rubric for the judges and an announcement. | `rubric.md` and `announcement.md` in each [round](../rounds/README.md) |
| D04 | Every round has a starter ZIP with the competition and a README only. Participants create the folder structure. | `_tools/build_starters.py` |
| D05 | Rubrics score 40 for the round's main test, 25 for the ICM skill, 20 for the EdubaWare skill and 15 for evidence and honesty. | [Scoring](scoring.md) |
| D06 | No two-person entries. | All briefs |
| D07 | Rounds open on the 1st and 3rd Wednesday. Entries are due the 2nd and 4th Wednesday at 11:59 PM Eastern. Results come a week later. | [Schedule](schedule.md) |
| D08 | C01 opens on Wednesday, January 6, 2027. | [Schedule](schedule.md) |
| D09 | The repository follows ICM, using the icm-architect and doc-clarity skills. People get `README.md` files with Mermaid diagrams. Agents get `AGENTS.md` and an agent readme. | [AGENTS.md](../AGENTS.md) |

## Proposed while drafting, for review

| # | Proposal | Reason |
|---|---|---|
| P01 | Entrants submit a repo and a tag. Judges build the ZIP from it and run it in a judging organisation. | Entrants work in separate organisations (D02). |
| P02 | No brief needs a second person. Entrants play other roles in separate chats. | Follows from D06. |
| P03 | Briefs were cut down to fit one week of building. | Follows from D07. Not yet tested with a real entrant. |
| P04 | EdubaWare is used from C01 instead of C09. | Learning the platform is part of the goal. |
| P05 | Three ICM skills were added to existing rounds: the entry file (C01), loading only what a step needs (C06), and a client as a record (C11). | They were missing or came too late. See the [skills map](skills-map.md). |
| P06 | Planted faults are kept out of the briefs. | Entrants would otherwise read them. |
| P07 | Late entries are not scored or placed. | COMP 18 did the same. |

## Still open

- The prize for each round, and whether C08, C16 and C24 get a bigger one.
- Whether the three judges are the same people as before, and whether a new judge brings a fresh pile.
- Whether Track 3 needs a different judge pool, since the hostile-persona and empty-arm rounds need more than reading.
- Whether checks written in code run inside EdubaWare. Nothing has been tested there yet.
- Whether entrants are admins of their own organisation, which C13 needs.
- Whether one person can link two of their own workspaces, which C23 needs.
