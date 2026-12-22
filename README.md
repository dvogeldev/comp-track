# comp-track

Working repository for the Clief Notes competition programme: what the past rounds taught, the material those rounds drew on, and the 24-competition curriculum built on top of them.

Almost everything here is plain Markdown with YAML frontmatter, plus one small script that builds the starter ZIPs — no binaries, readable in any editor and greppable with `rg`.

## The folders

| Folder | What it holds | Read it for |
|---|---|---|
| [`comps/`](comps/README.md) | Page text of every competition published in the classroom, COMP #8–#18 | How rounds were actually judged, what the field got wrong, the feedback-file shape |
| [`edubaware/`](edubaware/ANALYSIS.md) | All 29 EdubaWare classroom posts, plus an analysis of EdubaWare against ICM | The product the competitions are run in, and the vocabulary the briefs assume |
| [`curricula/`](curricula/README.md) | The next 24 competitions in three tracks (C01–C24), with schedule, judging standard and host notes | What gets run next, in what order, judged how |

Three folders support each round: [`announcements/`](announcements/) holds the post that opens it, [`starters/`](starters/README.md) builds the ZIP entrants download, and [`judges/`](judges/README.md) holds the rubrics and planted faults, which entrants must not see.

Hosts start with [`docs/RUNNING-A-ROUND.md`](docs/RUNNING-A-ROUND.md), the steps for one competition. [`docs/DECISIONS.md`](docs/DECISIONS.md) records what is settled, proposed and still open.

The first three form one line of reasoning rather than three archives:

```
comps/        what 11 rounds already proved
   ↓
edubaware/    the method and the runtime those rounds exposed
   ↓
curricula/    24 rounds designed to test what is still unproven
```

## Where the curriculum comes from

`curricula/README.md` is the competitor's guide; `curricula/HOSTS.md` is the organiser's overview; `curricula/SCHEDULE-AND-JUDGING.md` fixes cadence and judging; `curricula/SKILLS-MAP.md` lists the skill each round teaches.

- **24 competitions, two a month through 2027** — one week to build, one to judge, solo entries, Premium and VIP, same shape as COMP #8–#18.
- **Three tracks of eight**, each starting from the folder the previous track produced: *The Folder* (C01–C08, enforce → refuse), *The Room* (C09–C16, hand over → trace), *The Witness* (C17–C24, survive → fit → prove).
- **Additive by design**: every round adds one specialist to the entrant's practice and at least one reusable check to their kit. Skipping a round costs a later one.
- **Every concept is inherited, not invented.** Each rule in the curriculum table traces to a specific round or EdubaWare use case — "a must in code" from COMP 08, "the model labels, a script computes" from the warranty room, "the witness" from the stranger test.

## Provenance

- Competition and classroom text was captured from the Clief Notes Skool classroom (course `7634b927` for The Vault; `707392a6` for EdubaWare) via the Decster Skool MCP.
- **Page text only.** Attachment ZIPs (feedback packages, template kits, games) are not in this repository; the pages reference them and they are downloaded from Skool.
- Bodies are verbatim. The only edit is mechanical: the `## Resources` trailer the fetch appends is dropped, and frontmatter is added per file.
- COMP #1–#7 predate the classroom's Competitions module and were never captured; the module opens at #8.

## Conventions

- `comps/COMP-<NN>-<TITLE>.md` — one file per past round, `comp` in frontmatter as the sort key.
- `edubaware/<NN>-<slug>.md` — classroom posts in classroom order, plus `INDEX.md` and `ANALYSIS.md`.
- `curricula/` — briefs and standards, no captures.
- Relative links only, so the tree renders on GitHub and reads on disk.
- Claims about the product are cited to the file they came from; analysis is marked as analysis.

## Status

Captures complete for COMP #8–#18 and the EdubaWare classroom. All 24 rounds have a brief, a rubric, an announcement and a starter ZIP. Nothing has been tested inside EdubaWare yet. The 24-round curriculum is designed but not yet run: C01 opens on Wednesday, January 6, 2027. All dates are in `SCHEDULE-AND-JUDGING.md`.
