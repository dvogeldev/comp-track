# C01 starter

A starting folder for **C01, The Apprentice**. Copy everything in this folder to the top of your own repo.

The example job is a weekly client update. Stage 1 is finished. Stages 2 and 3 are yours, and the run stops until you complete them. Then replace the whole example with your real job.

You need Python 3.8 or newer. There is nothing to install.

## Try it

From the top of the folder:

```
python3 kit/stages/run_stages.py specialists/c01-apprentice specialists/c01-apprentice/runs/example
```

Stage 1 passes, then the run stops at stage 2 because it has no check. That is the first thing to fix.

Now open `specialists/c01-apprentice/runs/example/01-notes.md`, delete the `Client:` line and run it again. The run stops at stage 1 and says why. Put the line back.

## Make it yours

1. Write `stages/02-draft/check.py`, using stage 1's check as a model. Then do stage 3.
2. Replace the example with your own weekly job. Add stages if you need them, and keep at least three.
3. Rewrite `identity.md`, `rules.md` and `examples.md` for that job.
4. Update `START.md` so it describes your job.
5. Do a real run in its own folder under `runs/`.

## Put it in EdubaWare

Commit and tag your work, then make the ZIP:

```
git archive --format=zip -o practice.zip c01
```

In EdubaWare, open **Studio → Upload a template**, choose the ZIP, leave **Analyze instead of saving** off and wait for **Ready**. Then make a **New workspace** from it with **Only people you add**.

In the chat, type "Run this week's job".

## What is here

| Path | What it is |
|---|---|
| `START.md` | the entry file: where a new chat begins |
| `kit/stages/` | the stage runner, reused in later rounds |
| `specialists/c01-apprentice/` | the Apprentice: its rules, stages and runs |
| `state/` | where the work stands |
| `ledger/` | your feedback files and the changes you made from them |
