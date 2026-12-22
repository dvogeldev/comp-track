# Rounds - one folder for each competition

One job: keep all the files of one round together.

```mermaid
flowchart LR
  B["brief.md"] -->|"copied into"| Z["starter ZIP"]
  B -->|"agrees with"| R["rubric.md"]
  B -->|"agrees with"| A["announcement.md"]
  R --> J["results/"]
```

## Files in a round

| File | Reader | Content |
|---|---|---|
| `CONTEXT.md` | Agents. | The title, the track and the status. |
| `brief.md` | Entrants. | The competition. The starter ZIP contains an exact copy. |
| `announcement.md` | Members. | The post that opens the round. |
| `rubric.md` | Judges only. | The score bands and the planted fault. |
| `check.md` | Hosts. | The result of the check in stage 01. |
| `results/` | Judges, then entrants. | The scores, the placements and the feedback. Stage 03 makes this folder. |

## Status values

`draft`, `ready`, `open`, `judged`, `closed`. Only the stage contracts change the status.

## Inputs
- Working (this run): `{round}/brief.md`.
- Working (this run): `{round}/rubric.md`.
- Working (this run): `{round}/announcement.md`.

DO NOT load: other rounds.

## Process
1. Find the round in [_index.md](_index.md).
2. Change `brief.md` first.
3. Make the same change in `rubric.md` and `announcement.md`.
4. To add a round, copy `_templates/round/`. Then add its dates to `_shared/schedule.md`.
5. Run `python -I _tools/index.py rounds`.

## Outputs
- The changed files stay in the round folder.

## Check
`python -I _tools/check_rounds.py` shows 0 problems.
