# Comp track - agent readme

Read [AGENTS.md](AGENTS.md) first. This file tells you how the parts work together. It is the agent copy of [README.md](README.md), which is for people.

```mermaid
flowchart TD
  A["draft"] -->|"01_prepare: script check"| B["ready"]
  B -->|"02_open: person check"| C["open"]
  C -->|"03_judge: panel check"| D["judged"]
  D -->|"04_publish: person check"| E["closed"]
```

## The structure

- This is an ICM workspace. It is a library of round records with one pipeline.
- A round is a record. Its folder is `rounds/{round}/`.
- The stages do not have an `output/` folder. Each stage writes in the round folder, because one round must stay in one place.
- This file does the job of the root `CONTEXT.md`. The owner asked for an agent readme.

## One home for each fact

| Fact | Home |
|---|---|
| The job, the skills, the points and the disqualifier | `brief.md` in the round folder. |
| The planted fault and the score bands | `rubric.md` in the round folder. |
| The dates | `_shared/schedule.md`. |
| The status of a round | The `status:` line in the `CONTEXT.md` of the round. |
| The decisions of the owner | `_shared/decisions.md`. |

The rubric and the announcement repeat some facts, because people read them alone. `_tools/check_rounds.py` finds the copies that do not agree. If you change a fact, change its home first. Then change the copies.

## Commands

Run each command from the repository root.

| Command | Result |
|---|---|
| `python -I _tools/check_rounds.py` | Compares the files of all rounds. |
| `python -I _tools/check_rounds.py c01` | Checks one round before it opens and writes `check.md`. |
| `python -I _tools/build_starters.py` | Builds the 24 ZIP files in `_dist/`. |
| `python -I _tools/index.py rounds` | Writes `rounds/_index.md` again. |
| `python -I _tools/links.py` | Finds links that do not work. |

## Limits

- Keep this repository private. The rubrics and the git history contain the planted faults.
- DO NOT edit the page text in `comps/` or `edubaware/`. It is a copy of the published text.
- DO NOT edit `rounds/_index.md`. A script writes it.
- No round had a test in EdubaWare before December 22, 2026.
