---
title: Judgment Engineering — host overview (three curricula, 24 competitions)
sources: edubaware/ (guides, use cases, games), comps/ (COMP 08–18)
---

# Judgment Engineering — 24 competitions in three curricula

Three tracks of eight. Each track takes the previous track's finished folder as its starting material, so the 24 competitions are one ladder, not three separate courses. The competitor-facing guide is [README.md](README.md). What each round teaches is in [SKILLS-MAP.md](SKILLS-MAP.md) (draft).

| Track | Name | Competitions | Question it answers | Ladder rung |
|---|---|---|---|---|
| 1 | [The Folder](curriculum-1-the-folder.md) | C01–C08 | Can one person's judgment live in a folder, and does it enforce what it says? | enforce → refuse |
| 2 | [The Room](curriculum-2-the-room.md) | C09–C16 | When several roles share one folder, who changes what, and can a stranger open it? | hand over → trace |
| 3 | [The Witness](curriculum-3-the-witness.md) | C17–C24 | Can strangers, documents, cold runs and hostile people confirm the folder works? | survive → fit → prove |

## How each competition is built

Every competition has the same seven parts, so the rounds can be judged the same way. Each brief also states the skills taught, the lessons to take first, a self-check and an optional stretch.

1. **The job** — the specialist the entrant builds, named for its role.
2. **Your practice** — what it imports from earlier rounds, what it adds, and where that is used again.
3. **Brief** — what the folder must do.
4. **How it's judged** — what the judges run or play. This is the rung of the ladder.
5. **Planted trap** — a fault the judges plant that the entrant never sees. It is kept out of the briefs, in the judges' [rubrics](../judges/README.md).
6. **Disqualifier** — the one failure, stated in the brief, that removes an entry from placement.
7. **Evidence** — what gets committed so the result can be re-run.

## Why the order matters

- **Track 1 stops the folder lying about itself.** Its musts are enforced by code, its examples teach rules, its money stays with a person.
- **Track 2 stops it lying to other people.** Decisions link to sources, pens have owners, keys stay out, and a stranger can open the door.
- **Track 3 tests whether the first two were true.** A document cites the folder, a cold run reads it, an empty arm beats it, a hostile persona tries to break it, a coworker uses it on day one.

Skipping a track is possible only if its gates are already passing in the folder the entrant brings.

## Rules that carry across all 24

Taken from what the comps and EdubaWare findings name as failures:

- A rule in markdown alone is a request. A rule with a check that fails loudly is a constraint.
- Do not put the answer key, completed outputs or keys inside the folder a stranger loads.
- The AI computes nothing that a script can count, sum or date-check.
- A checker that proves a quote exists somewhere is not the same as a checker that proves it answers the field it sits in.
- Commit the questions before you rebuild, and report regressions alongside wins.
- A reassuring sentence the folder does not contain is a fabrication, however friendly it sounds.

## Cadence and intensity

Two competitions run each month of 2027. Each has **one week to build and one week to judge**, always Wednesday to Wednesday. Entries are solo. Each one is judged the way COMP 08–18 were: pinned clones, judging inside the folder, executed checkers, a planted trap the entrant never sees, and a named disqualifier stated in the brief. Full schedule, judging standard, and the disqualifier for all 24 are in [SCHEDULE-AND-JUDGING.md](SCHEDULE-AND-JUDGING.md). Each round also has a [rubric](../judges/README.md) for judges, an [announcement](../announcements/) to post, and a [starter ZIP](../starters/README.md) to attach.

## The 24

| Track 1 — The Folder | Track 2 — The Room | Track 3 — The Witness |
|---|---|---|
| C01 The Apprentice | C09 The Packager | C17 The Inspector |
| C02 The Gatekeeper | C10 The Warden | C18 The Extractor |
| C03 The Stylist | C11 The Recorder | C19 The Second Opinion |
| C04 The Tutor | C12 The Foreman | C20 The Challenger |
| C05 The Bookkeeper | C13 The Connector | C21 The Reviser |
| C06 The Librarian | C14 The Concierge | C22 The Adversary |
| C07 The Estimator | C15 The Relief | C23 The Coach |
| C08 The Steward | C16 The Studio | C24 The Colleague |

Every round is a complete specialist named for its role, like COMP 08–18. Each one ships the whole folder plus an offline checker; the round's focus is what the judges attack.

## Judging the additive path

The competitor guide asks entrants to keep one domain and one repo for all 24 rounds, with reusable checks in `kit/` imported rather than copied. When judging:

- Read the submitted specialist folder **and** the `kit/` checks it imports, at the pinned commit.
- From C06 onward, a kit check copied into a specialist instead of imported counts as a duplicate role file.
- Where **Imports** names a check from an earlier round, check that the entrant's earlier work is present in the repo. A late joiner may supply it unsubmitted.

## Totals

- 3 curricula
- 24 competitions (8 per track)
- Each track ends with a capstone (C08, C16, C24) that runs every gate in its track together.
