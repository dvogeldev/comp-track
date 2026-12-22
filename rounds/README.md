# Find or change a round

Every competition has its own folder with everything it needs. Pick one from [the list of rounds](_index.md).

```mermaid
flowchart LR
  B["brief.md<br/>what to build"] --> Z["Starter ZIP<br/>for entrants"]
  A["announcement.md<br/>the post"] --> M["Members"]
  R["rubric.md<br/>how to score it"] --> J["Judges only"]
```

## To change a round

1. Change `brief.md` first. The ZIP is made from it.
2. Make the same change in `rubric.md` and `announcement.md`.
3. Run `python -I _tools/check_rounds.py` from the top folder. It tells you if the three files disagree.

Don't change the brief or the rubric while a round is open.

## To add a round

Copy [the blank round](../_templates/round/brief.md) folder, fill it in, and add its dates to [the schedule](../_shared/schedule.md).

Results and feedback go in a `results/` folder inside the round once judging starts.
