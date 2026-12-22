# 03_judge - score one round

One job: score each entry and write its feedback.

## Inputs
- Working (this run): `../../rounds/{round}/brief.md`.
- Working (this run): `../../rounds/{round}/rubric.md`.
- Working (this run): `../../rounds/{round}/results/entries.md`.
- Reference (every run): `../../_shared/scoring.md`.
- Reference (every run): `../../_shared/judging-standard.md`.
- Reference (every run): `../../_templates/feedback.md`.

DO NOT load: the entries of the other judges.

## Process
1. Before the round closes, prepare the inputs from "Run it" in the rubric.
2. At the closing time, write `entries.md`. Give the repository, the tag and the commit of each entry.
3. Score each entry as `scoring.md` tells you.
4. Copy `feedback.md` one time for each entrant. Complete each copy.
5. After the check, change the status to `judged`. Then run `python -I _tools/index.py rounds`.

## Outputs
- `entries.md`, `scores.md`, `placements.md` in `rounds/{round}/results/`.
- `feedback/{entrant}.md` in `rounds/{round}/results/`.

## Check
The judges read `placements.md` together and agree on each placement and its reason.
