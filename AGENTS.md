# Comp track - agent map

This repository holds 24 competitions that teach ICM and EdubaWare. Each round is one folder. Four stages take a round from draft to results.

```mermaid
flowchart LR
  T["Your task"] --> R["One round: rounds/"]
  T --> S["Run a round: stages/"]
  T --> F["Rules and dates: _shared/"]
  T --> H["Past material: comps/, edubaware/"]
```

## Where things live

| Folder | What it holds |
|---|---|
| `rounds/` | One folder for each round: the brief, the rubric and the announcement. |
| `stages/` | The four steps that run a round. |
| `_shared/` | The rules, the dates and the decisions for all rounds. |
| `_templates/` | Blank files for a new round, feedback and the starter readme. |
| `_tools/` | The scripts. |
| `comps/` | The published pages of COMP 8 to COMP 18. |
| `edubaware/` | The 29 EdubaWare classroom posts and one analysis. |

## Route by task

| If the task is to | Read |
|---|---|
| Find a round or its status | [rounds/_index.md](rounds/_index.md). |
| Change one round | [rounds/CONTEXT.md](rounds/CONTEXT.md). |
| Prepare a round | [stages/01_prepare](stages/01_prepare/CONTEXT.md). |
| Open a round | [stages/02_open](stages/02_open/CONTEXT.md). |
| Judge a round | [stages/03_judge](stages/03_judge/CONTEXT.md). |
| Publish results | [stages/04_publish](stages/04_publish/CONTEXT.md). |
| Find a rule, a date or a decision | [_shared/CONTEXT.md](_shared/CONTEXT.md). |
| Find a past competition | [comps/CONTEXT.md](comps/CONTEXT.md). |
| Find an EdubaWare lesson | [edubaware/CONTEXT.md](edubaware/CONTEXT.md). |
| Learn how the parts work together | [README.agent.md](README.agent.md). |

## The rules

- Load one round at a time. DO NOT load all of `rounds/`.
- DO NOT put text from a `rubric.md` file in a brief, an announcement or a starter ZIP. It names the planted fault.
- DO NOT start a stage before the check of the last stage passes.
