---
title: Judgment Engineering — the competitor's guide
audience: individual competitors
competitions: 24, two a month, in three tracks
---

# Judgment Engineering — the competitor's guide

Twenty-four competitions through 2027, two a month. Each gives you one week to build. You enter alone, with one real line of work. You finish with a working practice: twenty-four specialists that all serve that work, a shared kit of checks they all use, a room other people can work in, and evidence that it holds up when strangers, documents and hostile people test it.

**The whole thing is additive.** Nothing you build is thrown away. Every round adds one specialist to your practice and at least one reusable check to your kit, and later rounds require what earlier rounds left behind. If you skip a round, a later round will ask for something you don't have.

- The brief for each round is in [the rounds index](../rounds/_index.md).
- The dates are in [schedule.md](schedule.md).
- How rounds are judged is in [judging-standard.md](judging-standard.md).

---

## How every round works

**You enter alone.** Every round can be done by one person, in your own EdubaWare organisation. Where a brief needs a customer, a learner or a second worker, you play that part in a separate chat.

**You have one week.** Rounds open on a Wednesday and close at 11:59 PM Eastern the next Wednesday. Keep the job small: a short job that is fully checked beats a big one that isn't. The [dates](schedule.md) are fixed for the year.

**One practice.** You keep one line of work and one repo for all 24 rounds. The layout is in section 3.

**Your repo is your EdubaWare template.** `START.md` sits at the top of the repo and routes to each specialist. Each round you upload the whole repo to your own EdubaWare organisation as a new version of the same template.

**Import checks, never copy them.** Reusable checks live in `kit/`. From C06, a check copied into a specialist disqualifies the entry.

**Start with last round's push.** From C02, make the one change your feedback asked for and log it in `ledger/pushes.md` before you build.

**Every specialist has** `identity.md`, `rules.md`, `examples.md`, `reference/`, `README.md`, and checks that run offline with no API key.

**What you download.** Each round's starter ZIP has two files: `COMPETITION.md` (the brief) and `README.md` (how to enter). You create the folder structure yourself, because deciding it is part of the skill.

**To submit:**

1. Tag your commit, for example `c01`.
2. Make the ZIP from the tag: `git archive --format=zip -o practice.zip c01`
3. Upload that ZIP to a fresh workspace in your own organisation and run the job once.
4. Post your repo link and the tag. Judges build the same ZIP from the same tag and deploy it in their own organisation, so if step 3 works for you, it should work for them.

Put what the brief asks you to submit in an `evidence/` folder inside the round's specialist. Never put keys, client names or private data in the repo.

**Reading a brief:** read the disqualifier first. *Stretch* is optional, for people who find the main challenge comfortable. It never affects whether you can place. Every round also has a fault planted by the judges that you are not told about.

---

## 1. Before round one: choose one line of work

Pick **one** real domain and keep it for all 24 rounds: your trade, your clients, your team's weekly job. Every specialist you build serves that same work. The Tutor teaches the job your Apprentice runs. The Bookkeeper counts the reports your Gatekeeper lets in. The Colleague onboards a new hire into the practice you built.

A made-up example teaches less (ICM Teacher). A domain you actually work in gives you real inputs, real examples to test with, and a reason to keep the folder after the prize is decided.

## 2. The concepts

These carry through every round. Each one comes from something the earlier competitions (COMP 08–18) or the EdubaWare material showed.

| Concept | What it means for you |
|---|---|
| **The folder** | A specialist is a folder: `identity.md`, `rules.md`, `examples.md`, `reference/`, `README.md`, and code. The model only knows what is on its path (Robo-Intern). |
| **A must in code** | A rule written only in markdown is a request. A rule with a check that fails loudly is a constraint (COMP 08). |
| **The model labels, a script computes** | Counting, summing and date math go in scripts. The model decides what a thing is; code decides how many (warranty room, COMP 08). |
| **A person holds the money line** | The AI prepares a decision. A named person makes it. A failing check blocks rather than warns (contract room). |
| **One canonical copy** | Each rule lives in one file. A second copy is a bug, not a variant (COMP 09). |
| **The witness** | Every round adds someone, or something, with no reason to believe you: code, a stranger, a document, an empty arm, a hostile person, a new colleague. |
| **The planted trap** | Judges plant a fault you never see. Build for the kind of failure the round is about, not the examples you wrote. |
| **The disqualifier** | One failure, stated in the brief, removes an entry from placement regardless of anything else. Read it first. |
| **Evidence, not description** | Commit the run, the transcript, the failed fixture and the regression. A loop you designed but never ran is a diagram (COMP 08). |

## 3. Your practice: one repo that grows

Keep everything in one repo. Each round adds to it; nothing is copied.

```
my-practice/
├─ START.md                where a new chat begins (from C01, tested on a stranger in C14)
├─ README.md               the door to your whole practice (rewritten in C14)
├─ kit/                    reusable checks every specialist imports, never copies
│   ├─ stages/             C01  stage-has-all-four-parts check
│   ├─ musts/              C02  one named check per rule, broken + clean fixtures
│   ├─ plates/             C03  measure output against a plate
│   ├─ refusal-scan/       C04  fails if an example supplies the answer
│   ├─ compute/            C05  counts, sums, date math, with the chain
│   ├─ sources/            C06  source tags, duplicate-role hash check
│   ├─ approval/           C08  approval record and blocking gate
│   ├─ ...                 one or more additions every round
├─ specialists/
│   ├─ c01-the-apprentice/
│   ├─ c02-the-gatekeeper/
│   └─ ...                 one folder per round
├─ state/
│   ├─ now.md              from C01
│   ├─ decisions.md        from C11
│   └─ next.md             from C15
└─ ledger/
    ├─ feedback/           every feedback file you receive
    └─ pushes.md           each round's "one push" and whether you made it
```

**The rule that makes it additive:** when a later specialist needs a check you already built, it imports it from `kit/`. If you copy it into the specialist instead, you have two canonical copies, and from C06 onward that is a disqualifier.

**The same repo is your EdubaWare template.** You upload it to your own organisation as a new version each round. Each round's starter ZIP holds only the competition and a README. You create the folders yourself.

You submit a repo link and a tag. Judges build the ZIP from that tag and run it in their own organisation.

## 4. The one-week rhythm

Rounds open on the 1st and 3rd Wednesday of the month and close the next Wednesday at 11:59 PM Eastern. All the dates are in [SCHEDULE-AND-JUDGING.md](schedule.md).

| When | Step |
|---|---|
| Wednesday | Read the brief, **disqualifier** first. Check **Imports** and that you have what it needs. Take the lessons under **Learn first**. |
| Thursday | Make last round's **one push** and log it in `ledger/pushes.md`. Write your checks and one broken fixture for each. |
| Friday to Sunday | Build the specialist on real inputs. Move anything reusable into `kit/`. |
| Monday | Run it the way the judges will. Try to break it yourself. |
| Tuesday | Save your evidence, failures included. Write down what it can't do. |
| Wednesday | Build the ZIP from your tag, run it in a fresh workspace, and submit before 11:59 PM. Nothing after that is read. |
| The week after | Judges score, and there is nothing to build. Catch up on a missed kit piece or take the next lessons. Your feedback arrives with the results. |

**Keep it small.** One short job, fully checked, beats a big one that half works.

---|---|
| Day 1 | Read the brief. Read the **disqualifier** first, then **Imports**, and check you have what it needs. |
| Day 1–2 | Apply last round's **one push** from your feedback file. Record it in `ledger/pushes.md`. |
| Day 2–3 | Write your checks and fixtures before the specialist. One broken fixture per rule, one clean fixture that stays quiet. |
| Day 3–9 | Build the specialist on real inputs from your domain. Promote anything reusable into `kit/`. |
| Day 10–11 | Run it the way the judges will (see **How it's judged**). Try to plant the trap on yourself. |
| Day 12 | Commit evidence: runs, transcripts, failures, regressions. Write what it can't do. |
| Day 13–14 | Build the ZIP from your tag, run it in a fresh workspace, run every check, submit before close. Nothing after close is read. |
| After close | Your feedback file arrives with the results. File it in `ledger/feedback/`. Its **one push** is your first job next round. |

---

## 5. Track 1 — The Folder (C01–C08)

**You learn:** to put your own judgment into a folder that enforces it.
**You start with:** one job you repeat, and an AI that forgets it between chats.

| # | You build | You add to your kit | You carry forward |
|---|---|---|---|
| C01 | **The Apprentice:** your weekly job as checked stages | stage check | the stage structure every later specialist uses |
| C02 | **The Gatekeeper:** refuses incomplete intake for that job | must-checks with fixtures | code-enforced rules, from here to C24 |
| C03 | **The Stylist:** keeps the job's output on one look | plate measurement | a fixed standard every output is held to |
| C04 | **The Tutor:** teaches someone your job without doing it | refusal scan for examples | refusing the disguised request |
| C05 | **The Bookkeeper:** turns the job's reports into one board | compute and chain | every number in your practice, computed |
| C06 | **The Librarian:** answers only from your reference layer | source tags, duplicate check, corrections log | one canonical copy; a memory with real rows |
| C07 | **The Estimator:** compares quotes against your scope library | scope matching | comparison without choosing |
| C08 | **The Steward:** prepares your costliest decision for a person | approval record, blocking gate | the money line |

**Track 1 outcome:** a single-user practice in which your rules are enforced by code, your numbers come from scripts, your answers come from your own reference, and nothing that costs money happens without a named person. **The Steward is your Track 2 starting material.**

## 6. Track 2 — The Room (C09–C16)

**You learn:** to open your practice to other people without losing control of it.
**You start with:** your C08 Steward and everything in your kit.

| # | You build | You add to your kit | You carry forward |
|---|---|---|---|
| C09 | **The Packager:** turns your Steward into a clean template | leak scan, packaging manifest | a deployable version of your practice |
| C10 | **The Warden:** every route a person has into your workspace | route map from an access export | knowing who can open what |
| C11 | **The Recorder:** numbered decisions and contradiction checks | `state/decisions.md`, contradiction scan | decisions every chat reads the same |
| C12 | **The Foreman:** staged teamwork with one pen per file | pen and sign-off logs, collision check | ownership of every file and stage |
| C13 | **The Connector:** one outside tool behind the boundary | key scanning in the leak scan, known-answer test | tools that can't leak keys or write unasked |
| C14 | **The Concierge:** the door, tested on a chat that has never met you | stranger-walk record | a README people can use; rewrite your practice README here |
| C15 | **The Relief:** hands work to the next shift or chat | `state/next.md`, handoff check | work that survives being handed over |
| C16 | **The Studio:** a client project across two chats | change-impact list | a shared room running every Track 2 gate together |

**Track 2 outcome:** a room a team can share. Decisions trace to sources, every file has one owner, tools are contained, a stranger can get in, and the next person can pick up where the last one stopped. **The Studio is your Track 3 starting material.**

## 7. Track 3 — The Witness (C17–C24)

**You learn:** to prove the practice works, to people and documents that owe you nothing.
**You start with:** your C16 Studio, your full kit, and every feedback file you have received.

| # | You build | You add to your kit | You carry forward |
|---|---|---|---|
| C17 | **The Inspector:** checks work against two standards, exact citations | scoped citation check | claims that point at the right provision |
| C18 | **The Extractor:** messy input into a fixed schema | value-against-quote check | values proven, not just quotes |
| C19 | **The Second Opinion:** two desks reconciled on evidence | disagreement list and source rulings | agreement checked, not assumed |
| C20 | **The Challenger:** your Studio against no folder at all | two-arm runner, committed rule, `limits.md` | knowing whether your folder earns its place |
| C21 | **The Reviser:** rebuilds one earlier entry from its feedback | sealed question set, regression report | the habit of reporting what got worse |
| C22 | **The Adversary:** a hard client to practise against | transcript checker | a way to rehearse the hardest conversation in your work |
| C23 | **The Coach:** a dated plan for one person's real life | interview gates with fallbacks, date check | plans that differ for real reasons |
| C24 | **The Colleague:** gets a new hire through day one in your practice | uncovered-question backlog | your whole practice, usable by someone new |

**Track 3 outcome:** a practice whose citations hold, whose values match their sources, that beats the same documents without it, that improves honestly, and that a new colleague can use on their first day.

---

## 8. What you finish with

After all 24 rounds, one repo holds:

- **24 specialists** serving one real line of work.
- **A kit** of reusable checks, each with broken and clean fixtures, used by every specialist and copied by none.
- **A shared room** with decisions, pens, handoffs and a tested door.
- **Evidence:** real runs, stranger walks, two-arm results, a sealed rebuild and transcripts against a hostile person.
- **A ledger** of 24 feedback files and the pushes you made from them.
- **A backlog** for the next stage of the practice, from the Colleague's uncovered questions.

And the skill: **judgment engineering**, turning what you know about your work into folders that a stranger can run, that refuse what they must refuse, and that leave evidence they did.

## 9. If you join late or miss a round

- You can enter any round, but **Imports** tells you what it needs. Build the missing pieces first, even if you don't submit them.
- Each track's capstone (C08, C16, C24) runs every gate in its track. Joining at Track 2 or Track 3 means your entry must already pass the earlier tracks' gates.
- A missed round can be rebuilt any time and used as your C21 Reviser entry.
