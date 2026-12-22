# Run a round

A round takes two weeks: one for entrants to build and one for you to judge. Everything happens on a Wednesday.

```mermaid
flowchart TD
  P["1. Prepare<br/>before the round"] --> O["2. Open<br/>opening Wednesday"]
  O --> J["3. Judge<br/>starts one week later, 11:59 PM Eastern"]
  J --> R["4. Publish<br/>two weeks after opening, by 11:59 PM Eastern"]
```

## 1. Prepare

Read the round's files, set the prize, and check that everything agrees: `python -I _tools/check_rounds.py c01`. For C01, have someone try it with only the starter ZIP. You're done when the check says `pass`.

## 2. Open

Post last round's results first, so entrants have their feedback. Build the ZIPs with `python -I _tools/build_starters.py`, then post the announcement and attach that round's ZIP from `_dist/`. You're done when you've downloaded the ZIP from the post and found two files in it.

## 3. Judge

Get your test inputs ready while the round is open. At the close, record each entry's repo, tag and commit. All judges score one shared entry first, then their own. [How to score](../_shared/scoring.md) has the details. You're done when the judges agree on every placement and its reason.

## 4. Publish

Send every entrant their feedback, including anyone disqualified. Post the placements with reasons, never scores. You're done when nobody is missing.

The dates are in [the schedule](../_shared/schedule.md). Your agent follows the `CONTEXT.md` file in each stage folder.
