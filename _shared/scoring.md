---
title: How to use the rubrics
audience: hosts and judges only
---

# How to use the rubrics

Each round's rubric is `rubric.md` in its folder under [`rounds/`](../rounds/README.md). Each one is a single page: disqualifiers, what to run, the planted fault, the scoring table, a tie-break and space for feedback notes.

**Do not share this repository with entrants.** Rubrics name the planted faults, and [skills-map.md](skills-map.md) and [tracks.md](tracks.md) hint at them. The planted faults also remain in this repository's history, because they used to sit in the briefs. Keep the repository private.

You have one week: entries close on a Wednesday at 11:59 PM Eastern and results are due by the same time the next Wednesday. Prepare the inputs while the round is still open.

## Before the round closes

1. Read the brief, then the rubric. They must agree. The brief publishes the four things that carry the weight, and the rubric scores only those.
2. Prepare the inputs listed under **Run it**. Use the same ones for every entry.
3. Declare any conflict of interest, and swap that entry with another judge.

## Judging an entry

1. **Pin it.** Use the tagged commit as it was at close.
2. **Deploy it.** `git archive --format=zip -o entry.zip <tag>`, then upload it to a fresh workspace in the judging organisation. You never need access to the entrant's own organisation.
3. **Check for disqualifiers** first. A disqualified entry isn't placed, but still gets full feedback.
4. **Run it, then plant the fault.** Plant it in your copy or your input, never in the entrant's repo.
5. **Score it** from what happened, not from what the README says. Choose the band first, then the number. If two bands both fit, take the lower one and write down why.

An entry that can't deploy scores 0 for the EdubaWare dimension. Run it locally for the rest and say so in the feedback.

## Points

| Dimension | Points |
|---|---|
| The round's own test | 40 |
| The ICM skill in the folder | 25 |
| The EdubaWare skill | 20 |
| Evidence and honesty | 15 |

The first three have a different name and description in every round. If an entry misses the planted fault, it can score at most 31 of the 40.

The *Stretch* in the brief is never scored.

## Agreeing the result

1. All three judges score **one shared entry** first and compare. In COMP 18, one judge's pile was scored more generously than the others, and this shows it early.
2. Each judge then scores their own pile alone.
3. Each judge nominates their best entries. Another judge runs those again before the panel meets.
4. Use the rubric's tie-break when entries are within three points of each other. Run it on all of them, or on none.
5. Publish placements and reasons, never scores.

## Feedback

Every entrant gets a file, including anyone disqualified. It says which skill was shown and which wasn't, quotes the file and line, and gives one push that takes an afternoon.
