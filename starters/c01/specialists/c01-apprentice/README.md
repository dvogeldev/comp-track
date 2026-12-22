# The Apprentice

Runs the weekly client update in stages.

1. Read `identity.md` and `rules.md`.
2. Make a folder for this run, such as `runs/2027-02-01/`, and put the input there as `input.md`.
3. Open the first stage's `stage.md`. Do only that stage and save its output in the run folder.
4. Run the check for that stage, using its number:
   `python3 kit/stages/run_stages.py specialists/c01-apprentice specialists/c01-apprentice/runs/2027-02-01 --through 01`
5. If it says STOP, tell the person why and fix that stage. Do not open the next one.
6. If it passes, update `state/now.md` and move to the next stage.
