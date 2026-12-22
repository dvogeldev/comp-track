# Shared reference - which file to read

One job: hold the rules that are the same for all rounds. Read only the file that you need.

```mermaid
flowchart LR
  Q["What do you need?"] --> D["A date: schedule.md"]
  Q --> J["A judging rule: judging-standard.md"]
  Q --> P["Points and method: scoring.md"]
  Q --> K["What a round teaches: skills-map.md"]
  Q --> T["Why the order is fixed: tracks.md"]
  Q --> G["The guide for entrants: series-guide.md"]
  Q --> C["What the owner decided: decisions.md"]
```

| File | Can you give it to entrants? |
|---|---|
| [schedule.md](schedule.md) | Yes. |
| [series-guide.md](series-guide.md) | Yes. Its links work only in this repository. |
| [judging-standard.md](judging-standard.md) | No. |
| [scoring.md](scoring.md) | No. |
| [skills-map.md](skills-map.md) | No. It gives hints about the planted faults. |
| [tracks.md](tracks.md) | No. It gives hints about the planted faults. |
| [decisions.md](decisions.md) | No. |

## Check
A change to one of these files applies to all rounds. A person approves the change before you commit it.
