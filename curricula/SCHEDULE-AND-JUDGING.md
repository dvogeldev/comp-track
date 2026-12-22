---
title: Schedule and judging standard — 24 bi-weekly competitions
applies to: curriculum-1-the-folder.md, curriculum-2-the-room.md, curriculum-3-the-witness.md
---

# Schedule and judging standard

## 1. Cadence

- One competition every **two weeks**. 24 competitions = 48 weeks (about eleven months).
- Each competition runs in **two phases**:
  - **Week 1 (open):** brief published, entries open, Premium and VIP only, as in COMP 08–18.
  - **Week 2 (close and read):** submissions close on a fixed day. Judging starts after close, never before.
- Week numbers below are relative: C01 opens in week 1, C02 in week 3, and so on. Set the calendar once the start date is fixed.
- Competitions in the same track do not overlap. The next opens when the previous one's feedback package is posted.

| Track | Competitions | Weeks (opens) |
|---|---|---|
| 1 — The Folder | C01–C08 | 1, 3, 5, 7, 9, 11, 13, 15 |
| 2 — The Room | C09–C16 | 17, 19, 21, 23, 25, 27, 29, 31 |
| 3 — The Witness | C17–C24 | 33, 35, 37, 39, 41, 43, 45, 47 |

## 2. The intensity standard

Matches what COMP 08–18 actually did. Every round must include all five:

1. **Pinned judging.** Each entry is a repo and a tag. Judges pin the tagged commit at close, build the ZIP from it with `git archive`, and deploy it in the judges' own EdubaWare organisation. Entrants work in their own organisations, so judges never need access to them. Late commits are not read.
2. **Judged inside the folder.** Comments and pitches get an entrant through the door only. The judging reads identity, rules, examples, reference and code.
3. **Executed, not trusted.** Every checker in the field runs on a clean clone, and every entry runs in a fresh EdubaWare workspace. Any checker that won't run on a normal setup is named in the feedback file.
4. **A planted trap.** Each round the judges plant one fault. The brief says that there is one, but not what it is. Entrants who miss it are named.
5. **A named disqualifier.** Each round has one failure that removes an entry from placement regardless of score. It is stated in the brief before close.

Plus, as before:

- Three judges, each with an isolated pile, then a panel. Nobody reads another judge's folder until the shortlists are signed.
- A feedback file for every entrant: the read, one push, and worth-a-look links. Feedback is written after the panel, not before.
- **Placement and reasons only, no scores published.** Scores start arithmetic arguments, not judgement arguments.
- **The brief's published question is the rubric.** Each brief publishes the four things that carry the weight and their points. The [rubric](../judges/README.md) scores exactly those, and may not be changed after close. If the rubric drifts, the round says so, as COMP 10 did.

Prize: set per round by the host. Earlier rounds used $500 (COMP 12) and $1,000 in credits (COMP 14, 16). Keep the top prize at or above that level for the Track capstones (C08, C16, C24).

## 3. Entry rules

- Entry requires a repo the judges can open, and a tag dated on or before close. Late entries are read at the pin and labelled late.
- Each entrant may enter a round once. A second entry is allowed only if the first is disclosed, and the two go to different judges (COMP 10 precedent).
- Repos that disappear after close are scored from the pin already captured. An entry that cannot be reached at judging is not placed, but its feedback file still says what was read.
- Judges disclose any conflict before reading a pile. A conflict means the entry goes to another judge.

## 4. Per-competition disqualifiers

Every round is a complete specialist, named for its role. The disqualifier is stated in the brief. Full briefs are in the three curriculum files.

| # | Competition | The job | Disqualifier (in brief) |
|---|---|---|---|
| C01 | The Apprentice | run a weekly job as checked stages | a stage with no check, or a prose-only check |
| C02 | The Gatekeeper | refuse incomplete intake | any *must* with no code behind it |
| C03 | The Stylist | keep repeated output on one look | drift judged by model opinion |
| C04 | The Tutor | teach without doing the work | answer supplied in disguise, or examples larger than rules |
| C05 | The Bookkeeper | weekly reports into one board of counts | any count, sum or date math done by the model |
| C06 | The Librarian | answer only from a kept reference, learn from corrections | duplicate role file, or empty memory |
| C07 | The Estimator | compare quotes against a scope library | recommending a quote, or totals not recomputed |
| C08 | The Steward | prepare a costly decision for a person | any send, pay or sign without an approval record |
| C09 | The Packager | turn a folder into a clean template | any answer, test material or key in a clean upload |
| C10 | The Warden | every route a person has into a workspace | a missed route |
| C11 | The Recorder | keep decisions, catch contradictions | undetected contradiction, or unsourced decision |
| C12 | The Foreman | coordinate staged work, one pen per file | silent last-save-wins, or stage passed without owner |
| C13 | The Connector | use an outside tool inside a boundary | any key exposed, or any write without approval |
| C14 | The Concierge | the door and a stranger's first five minutes | "add every file", or no recorded stranger walk |
| C15 | The Relief | hand a job to the next shift or chat | lost open item, or settled question re-asked |
| C16 | The Studio | client project, several deliverables, two chats | a deliverable contradicting a current decision |
| C17 | The Inspector | check work against two standards with exact citations | checker that finds the quote anywhere, not in the cited provision |
| C18 | The Extractor | messy input into a fixed schema | value contradicting its quote, or schema shrinking |
| C19 | The Second Opinion | two desks, reconciled on evidence | disagreement settled by vote or confidence |
| C20 | The Challenger | does the folder beat no folder | winner without the pre-committed rule |
| C21 | The Reviser | rebuild an earlier entry honestly | questions committed after the rebuild |
| C22 | The Adversary | a hard-to-move person to practise against | persona softens or breaks character |
| C23 | The Coach | a dated plan for one real life | plans differing only in names, or invented experience |
| C24 | The Colleague | a coworker for a new hire's first day | any specific the folder does not contain |

**Standing disqualifier, every round from C06:** a reusable check copied into a specialist instead of imported from the entrant's `kit/`. It sits alongside the round's own disqualifier. Judges read the specialist and the `kit/` checks it imports at the pinned commit, and confirm the round's "Your practice (additive)" block: same domain, the named imports present, the named addition committed to `kit/`, and last round's push logged in `ledger/pushes.md`.

## 5. Feedback package (each round)

Same shape as COMP 08 onwards:

1. **The read:** what the entry is, the strongest thing in it, cited to its own files.
2. **The planted trap:** whether the entrant caught it, and the exact line where it was or was not caught.
3. **One push:** the single change that most improves the entry. Costs an afternoon, not a week.
4. **Worth-a-look links:** two other entries, chosen for overlap.
5. **Field lessons:** what the round showed and what it missed, one paragraph each.

Round write-up is posted with the placement. Placement is named with its reason.

## 6. Open decisions for the host

- Start date, to set the week calendar.
- Prize amount per round, and whether all 24 carry a prize or only the three capstones.
- Whether the three judges are the same people as before, and whether a new judge brings a fresh pile.
- Whether Track 3 needs a different judge pool, since the hostile-persona and empty-arm rounds need more than reading.
