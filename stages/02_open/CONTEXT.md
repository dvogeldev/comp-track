# 02_open - publish one round

One job: give the owner the post and the ZIP file for the round.

## Inputs
- Working (this run): `../../rounds/{round}/check.md`.
- Working (this run): `../../rounds/{round}/announcement.md`.
- Reference (every run): `../../_shared/schedule.md`.

DO NOT load: `rubric.md`. DO NOT give it to an entrant.

## Process
1. If the first line of `check.md` is not `pass`, stop.
2. Make sure that the results of the last round are public. The entrants need their feedback first.
3. Run `python -I _tools/build_starters.py`.
4. Give the owner `announcement.md` and the ZIP file of this round from `_dist/`. The owner posts them on the opening date.
5. After the check, change the status to `open`. Then run `python -I _tools/index.py rounds`.

NOTE: The brief and the rubric do not change while a round is open.

## Outputs
- The ZIP file in `_dist/`.
- The status `open`.

## Check
A person opens the public post, downloads the ZIP file and finds two files in it.
