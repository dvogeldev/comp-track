---
title: Running a round
audience: hosts and judges only
---

# Running a round

The steps for one competition, from preparation to results. The dates for each round are in the [schedule](../curricula/SCHEDULE-AND-JUDGING.md#1-dates).

## Before it opens

1. Read the brief in [`curricula/`](../curricula/README.md) and the matching [rubric](../judges/README.md). Check that they agree.
2. Change anything that needs changing in the brief, then build the ZIPs: `python3 starters/build.py`. They go in `starters/dist/`.
3. If you changed the job, skills or disqualifier, make the same change in the announcement and the rubric. They are not generated from the brief.
4. Fill in `[PRIZE]` in the [announcement](../announcements/).
5. Do a trial run with only the starter ZIP. For C01 this is essential.

## Opening Wednesday

1. Post the previous round's results first, so that entrants have their feedback.
2. Post the announcement and attach that round's ZIP from `starters/dist/`.

## While it is open

Prepare the judges' inputs listed in the rubric under **Run it**. Don't change the brief or the rubric.

## Closing Wednesday, 11:59 PM Eastern

Record each entry's repo, tag and commit. Nothing pushed later counts.

## Judging week

Follow [how to use the rubrics](../judges/README.md): one shared entry first, then separate piles, then the panel.

## Results Wednesday, by 11:59 PM Eastern

1. Send every entrant their feedback file, including anyone disqualified.
2. Publish placements with reasons, and no scores.
3. Note anything to fix in later rounds in [DECISIONS.md](DECISIONS.md).

## What must stay private

`judges/`, `docs/`, `curricula/HOSTS.md` and `curricula/SKILLS-MAP.md`. The planted faults are also in this repository's history, so keep the whole repository private. Entrants need only the announcement and the ZIP.
