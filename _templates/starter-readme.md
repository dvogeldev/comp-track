# {code} {title}: read me first

Welcome to round {number} of 24. You enter alone, and entries close on **{due}**. This ZIP has two files:

- **`COMPETITION.md`**: what to build, what you'll learn and how it's judged.
- **`README.md`**: this file, on how to enter.

There is no folder to fill in. Deciding how to lay out your folder is part of the skill, so you create it yourself.

## Start here

1. Read `COMPETITION.md`. Look at the **disqualifier** first.
2. Take the lessons under **Learn first**.
3. {start}
4. Build, and use **Check yourself** as you go.

## What you need

{need}

## What your entry must have

You decide how everything inside is organised. These few names stay the same for everyone, so that later rounds and the judges can find things:

- **One repo for all 24 rounds**, about one real line of work.
- **`START.md` at the top**, telling a new chat where to go.
- **`specialists/{slug}/`** for this round. It includes `identity.md`, `rules.md`, `examples.md`, `reference/`, a `README.md` and an `evidence/` folder with the items listed under **Submit**.
- **`kit/`** for checks you will reuse. They run offline, with no API key.
- **`ledger/pushes.md`**, where you note each change you make from your feedback, starting in round 2.

**Import shared checks from `kit/`. Don't copy them.** {copy}

**Leave out** keys, passwords, client names and anything private. If you use real work, change the names first.

The two files in this ZIP are for you. They don't need to be in your entry.

## How to submit

1. Commit your work and tag it: `git tag {tag}`, then `git push origin {tag}`
2. Make a ZIP from the tag: `git archive --format=zip -o practice.zip {tag}`
3. In your own EdubaWare, upload it under **Studio → Upload a template**, deploy a fresh workspace and run the job once. The judges do the same in theirs, so if it works for you it should work for them.
4. Post your repo link and the tag `{tag}` in the competition thread before {due}. If the repo is private, give the judges access first.

Work added after the close isn't read.

## What happens next

Judges run every entry and plant one fault that you aren't told about. Placements are published with reasons. Everyone gets a personal feedback file that ends with one change to make before the next round.

*ICM is Interpretable Context Methodology, created by Jake Van Clief and David McDermott.*
