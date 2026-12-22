# 04_publish - publish the results of one round

One job: give each entrant the feedback and publish the placements.

## Inputs
- Working (this run): `../../rounds/{round}/results/placements.md`.
- Working (this run): `../../rounds/{round}/results/feedback/`.
- Reference (every run): `../../_shared/schedule.md`.
- Reference (every run): `../../_shared/judging-standard.md`.

DO NOT load: `scores.md`. The scores stay private.

## Process
1. If an entrant has no feedback file, stop. Tell the person which entrant.
2. Write the results post in `results/post.md`. Give the placements, the reasons and the field lessons.
3. Give the owner the post and the feedback files. The owner sends them before the results time.
4. If a later round needs a correction, write it in `_shared/decisions.md`.
5. After the check, change the status to `closed`. Then run `python -I _tools/index.py rounds`.

## Outputs
- `post.md` in `rounds/{round}/results/`.
- The status `closed`.

## Check
A person compares the entrants in `entries.md` with the feedback that the owner sent. No entrant is missing.
