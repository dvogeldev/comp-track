---
title: "📦 COMP #11: THE CARTOGRAPHER"
description: "How judging was done, results, field notes"
comp: 11
lesson_id: 56223bf1d43d45a1ae8986812ad89adf
url: https://www.skool.com/cliefnotes/classroom/7634b927?md=56223bf1d43d45a1ae8986812ad89adf
published: true
---

*In your own folder, record the route a new reader actually takes and where they stop.*

## HOW THE JUDGING WAS ACTUALLY DONE

We cloned every repo and pinned it to its last commit before the deadline. Nobody got judged on late work, and nobody lost credit for early work. Only two repos had any post-deadline commits at all. Cleanest field this competition has run.

Then we read file by file. Identity, rules, examples, the reference layer, the code. We ran every checker in the field on our own machine instead of taking it on trust. Three would not run on a normal setup.

Then we tried to open the source each card points at and check whether the card told the truth. That worked for eleven entries. Nine of those shipped the territory inside the repo, pinned or frozen. Two pointed at something public we could clone. For the other twenty-nine the territory was a private account, a private client system, or a repo we could not reach, so a card could be read and never checked.

Eleven is not how far we were willing to go. It is how far the field let us go.

On one gate we planted a bad citation to see if it would fire. Comments got you through the door. The judging happened inside the folders.

## WHAT THE FIELD SHOWED

Three lines split this field.

The first is the one rule, and it held. The brief named one mechanical failure: a README that tells the reader to add every file has failed. We searched all forty. Nobody did it. Every hit was either a rule against it or a fixture broken on purpose, and the sharpest of those tests whether a parenthetical negation can launder an imperative. A negation only counts when it leads the line. Name a failure precisely and this community stops doing it. Worth knowing for how we write the next brief.

The second is enforcement, now the baseline rather than the edge. Sixteen entries ship a checker that runs offline with no API key. Last cycle nine did and we called it the headline. This cycle the checkers got better. One broken fixture per gate, each blocked by its own named check, is close to

standard. The best of them also ships a clean fixture to prove the gate stays quiet on honest prose, and prints what it cannot catch, because in English an imperative shares its words with plain description.

The third is the cold walk, and it decided the round. About half the field shipped a receipt of a reader entering a catalog, opening one card, and stopping. The top of the field is almost exactly that set. The strongest verification in the whole competition did not make the top three, because it proved the maps were true and never showed a reader walking one. Different claims. This week we scored the walk.

## ✅ WHAT HELD UP

- Adam James's Cartographer, the winner. A true outsider read the README for twenty minutes and never reached the catalog. The failure is on tape with his coaching left in, and the door went from 904 words to 471.

- Marcelo Michelsohn's Pipeline Coral. A control run: same model, same questions, pointed at the code with no map, before he changed a card. It found two things his cards understated, and he published it.

- Jodi Paige-Lee's job-fit-cartographer. A verifier that runs the engine instead of reading it, which caught demo data claiming 68 when the code returns 64.

- Duane Garnes's bramwell-cartographer. The thing that writes the cards and the thing that blesses them are different programs, and the second one failed the first in public.

- Jeff Van Leenen's wayfinder-cartographer. A generated index so a judge can check citations into a territory that cannot ship, built to fail loud instead of passing blind.

- Jorge Castro's dont-read-the-ledger. Fourteen broken fixtures, each blocked by its own named check, plus a clean control proving the gate stays quiet on good prose.

- Alexandre Schwager's cruise-data-cartographer. A foreign key whose name lies, and two empty tables that mean opposite things, with the cards saying which is which.

- Craig Howard's folder-cartographer. Three public frameworks anyone can clone and re-check. We planted a bad line number and the gate caught it by name.

- Gina Wang's curriculum-cartographer. The same folder run unedited against two real public repos pinned at commits, and a published failure where a smaller model quoted her rules correctly while describing files it never opened.

- Jannetje van Leeuwen's paper-trail. A status field fully populated and completely dead, 44 successes out of 24,000 across sixteen years, and a card that hands you no number.

- Alyshia Perri's boldly-lead-cartographer. Found a contract specified twice, the copies disagreeing, neither marked canonical, and refused to settle it because that is not a map's call.

- Payce Cunningham's cartographer. The first catalog shipped the wrong Owner. The repo keeps the miss and the self test keeps it red.

The full roster is in the package. Every entrant, every build, and the idea each one owns.

## ⚠️ WHAT WAS MISSED

The unanchored map. This cycle's version of the empty memory. Twenty-nine of the forty maps describe something a reader cannot open. The cards cite a file and a line, and the citation resolves for the author and nobody else. Some of that card craft is among the best in the field, and none of it can be checked, so a reader has to trust the map exactly where the brief said the source wins. Three entrants solved it and their answers are worth stealing. Duane Garnes pins the territory inside the repo. Jeff Van Leenen ships an index generated from the source instead of the source. Payce Cunningham ships excerpt files, so the private tree never opens and the quotes still get checked.

The territory nobody will change. Everyone watched the hard line, do not map the methodology, and two entries brushed it. The rule that actually bit was quieter: something someone will change, not something you will only describe. Five builds are weak there. Three are careful reconstructions built for real confidentiality reasons, one is a released typeface, one is a landscape of organizations, not a folder anyone edits. Gina Wang bought the points back by running the identical folder against two real public repositories pinned at commits, so the invented territory reads as a worked example and the portability gets proved somewhere real.

The gate nobody has watched fail. Several builds ship a checker that passes with nothing to show it can fail. One advertises a self test flag the script silently ignores, because there is no self test mode and no broken fixtures anywhere in the repo. A checker that has only ever returned green is a claim wearing a script's clothes. One broken fixture per gate is the whole fix, and it takes an afternoon.

## THE FILES

`README.md`, the roster. Every entrant, every build, and the idea each build owns. Read it before your own file.

`your-name.md`, one per entrant. What you built in a line, a read of each of the four criteria the brief named, two things that worked with the file path or the command behind them, two fixes you can act on this week, and the one thing that would have moved you up. The file is yours to use.

## HOW TO USE YOURS

Read your own file first. Then read two others. The overlaps are the point, and this cycle they are unusually specific: three builds independently found a way to let a stranger check citations into a territory that cannot be published, and none of them had seen the others.

If the fixes in your file cost an afternoon, spend the afternoon. Updated builds get re-read.

## WHAT'S NEXT

The Feedback module is permanent. Every package lands there in this shape: the read, the roster of named ideas, the field lessons.

Two repositories returned 404 while their owners' accounts sat live and public. We scored neither down and neither up. If that was yours and the repo is private, that is a two click fix, and it is worth sending so the work gets read.

This was the last competition with a Lyceum seat on the line. The two entries at the top proved opposite halves of the same standard. One built evidence a stranger can re-run. One built evidence a stranger already failed against. Both are worth reading end to end.
