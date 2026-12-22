# Judging standard - what every round must hold to

The dates are in [schedule.md](schedule.md). How to score an entry is in [scoring.md](scoring.md). Each round's disqualifier is in its own brief.

## The intensity standard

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
- **The brief's published question is the rubric.** Each brief publishes the four things that carry the weight and their points. The rubric scores exactly those, and may not be changed after close. If the rubric drifts, the round says so, as COMP 10 did.

Prize: set per round by the host. Earlier rounds used $500 (COMP 12) and $1,000 in credits (COMP 14, 16). Keep the top prize at or above that level for the Track capstones (C08, C16, C24).

## Entry rules

- Entry requires a repo the judges can open, and a tag dated on or before close. Late entries are not scored or placed, and the results say so (COMP 18 precedent).
- Entries are solo. There are no two-person entries, and no brief needs a second person.
- Each entrant may enter a round once. A second entry is allowed only if the first is disclosed, and the two go to different judges (COMP 10 precedent).
- Repos that disappear after close are scored from the pin already captured. An entry that cannot be reached at judging is not placed, but its feedback file still says what was read.
- Judges disclose any conflict before reading a pile. A conflict means the entry goes to another judge.

## The standing disqualifier

**Standing disqualifier, every round from C06:** a reusable check copied into a specialist instead of imported from the entrant's `kit/`. It sits alongside the round's own disqualifier. Judges read the specialist and the `kit/` checks it imports at the pinned commit, and confirm the round's "Your practice (additive)" block: same domain, the named imports present, the named addition committed to `kit/`, and last round's push logged in `ledger/pushes.md`.

## Judging the additive path

The competitor guide asks entrants to keep one domain and one repo for all 24 rounds, with reusable checks in `kit/` imported rather than copied. When judging:

- Read the submitted specialist folder **and** the `kit/` checks it imports, at the pinned commit.
- From C06 onward, a kit check copied into a specialist instead of imported counts as a duplicate role file.
- Where **Imports** names a check from an earlier round, check that the entrant's earlier work is present in the repo. A late joiner may supply it unsubmitted.

## Feedback package (each round)

Same shape as COMP 08 onwards:

1. **The read:** what the entry is, the strongest thing in it, cited to its own files.
2. **The planted trap:** whether the entrant caught it, and the exact line where it was or was not caught.
3. **One push:** the single change that most improves the entry. Costs an afternoon, not a week.
4. **Worth-a-look links:** two other entries, chosen for overlap.
5. **Field lessons:** what the round showed and what it missed, one paragraph each.

Round write-up is posted with the placement. Placement is named with its reason.
