# 01_prepare - make one round ready to open

One job: make sure that the files of one round agree and have no blanks.

## Inputs
- Working (this run): `../../rounds/{round}/brief.md`.
- Working (this run): `../../rounds/{round}/rubric.md`.
- Working (this run): `../../rounds/{round}/announcement.md`.
- Reference (every run): `../../_shared/schedule.md`.

DO NOT load: other rounds, `comps/`, `edubaware/`.

## Process
1. If an input is missing, stop. Tell the person which one.
2. Read the three files. Correct the text that is not clear.
3. Ask the owner for the prize. Write it in `announcement.md`.
4. For C01, ask a person to do a trial with the starter ZIP only.
5. Run `python -I _tools/check_rounds.py {code}`.
6. If the check passes, change the status to `ready`. Then run `python -I _tools/index.py rounds`.

## Outputs
- `check.md` in `rounds/{round}/`.
- The status `ready`.

## Check
The first line of `check.md` in the round folder is `pass`. The script writes this file.
