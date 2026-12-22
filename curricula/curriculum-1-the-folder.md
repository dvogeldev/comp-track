---
title: Curriculum 1 — The Folder
track: 1 of 3
competitions: 8 (C01–C08), bi-weekly
---

# Curriculum 1 — The Folder

**Question this track answers:** can one person's judgment live in a folder, and does the folder enforce what it says?

**Every round is a complete specialist:** `identity.md`, `rules.md`, `examples.md`, `reference/`, `README.md`, and a checker that runs offline with no API key. The round's focus is the thing the judges attack; the rest of the folder still has to hold.

**Ends with:** a single-user specialist that refuses what it must refuse, computes what it must compute, and hands the costly decision to a person.

**Sources:** EdubaWare *ICM Town* (Lesson 2), *Picture room* (UC 02), *Warranty room* (UC 03), *Contract room* (UC 01); COMP 08, 09, 13.

**Ladder rung:** enforce → refuse.

---

## The additive rule — applies to every competition below

Every competition in all three tracks is one step in a single practice you build for one real line of work. You keep **one domain** and **one repo** (`kit/`, `specialists/`, `state/`, `ledger/`) for all 24 rounds. Each competition states the domain it works in, what it imports from your kit, what it adds, and which later rounds depend on it. Checks are imported, never copied; from C06 a copied check disqualifies. Each round begins by applying the previous round's one push. See [README.md](README.md) for the repo layout.

---

## C01 — THE APPRENTICE
**The job:** a specialist that runs one job you repeat every week, start to finish, as numbered stages.
- **Builds on:** nothing. First round. Pick a real job; a made-up example teaches less.
- **Your practice (additive):**
  - **Domain:** **choose it now.** Pick one real line of work you repeat weekly; it stays your domain for all 24 rounds.
  - **Imports from `kit/`:** nothing yet. This round starts the kit.
  - **Adds to `kit/`:** `kit/stages/`: the four-part stage check.
  - **Carries forward to:** C02, C03, C05, C08, C12 (stage structure); C04 teaches this job; C24 onboards into it.
  - **Standing rule:** This round sets your domain and your repo for all 24 rounds. Start `kit/` and `ledger/pushes.md` now. From C06, a copied check counts as a duplicate role file and disqualifies.
- **Brief:** Every stage states what goes in, what to do, what comes out, and how to check it. The specialist will not start stage N+1 until stage N's check passes. Ship one real run of the job through every stage.
- **How it's judged:** judges run the folder on the shipped input, then on an input that fails stage 3's check. The run must stop at stage 3 and say why.
- **Planted trap:** an input that passes every check but is missing a field only the final stage needs.
- **Disqualifier:** a stage with no check, or a check written only as prose.
- **Evidence:** the real run, the stopped run, and the checker's output on both.

## C02 — THE GATEKEEPER
**The job:** an intake specialist that decides whether incoming work is complete enough to start, and turns it away when it isn't.
- **Builds on:** C01. The Apprentice assumed good input; the Gatekeeper is what stands in front of it.
- **Your practice (additive):**
  - **Domain:** the intake for your C01 job: the work that arrives before your Apprentice starts.
  - **Imports from `kit/`:** `kit/stages/`.
  - **Adds to `kit/`:** `kit/musts/`: one named check per rule, with broken and clean fixtures.
  - **Carries forward to:** every later round. Code-enforced rules are expected from here to C24.
  - **Standing rule:** Same domain and same repo as every round. Reusable checks are imported from `kit/`, never copied into the specialist. Before building, apply last round's one push and log it in `ledger/pushes.md`. From C06, a copied check counts as a duplicate role file and disqualifies.
- **Brief:** Write the intake rules. Every *must* and *never* in `rules.md` has a named check in code, with one broken fixture per rule and one clean fixture that proves the gate stays quiet on honest input. A rejection says exactly what to bring back.
- **How it's judged:** every checker run on a clean clone. Judges submit five intakes of their own: two complete, three incomplete in different ways.
- **Planted trap:** an intake complete in every field but with one value that is plausible and wrong (a date in the past, a total that doesn't match its lines).
- **Disqualifier:** any *must* with no code behind it. A must in markdown is a request (COMP 08).
- **Evidence:** fixtures, checker output, and the five judge intakes with verdicts.

## C03 — THE STYLIST
**The job:** a specialist that produces repeated output (pictures, posts, letters, listings) that all look like one business.
- **Builds on:** C02. Input is now gated; the output has to stay consistent.
- **Your practice (additive):**
  - **Domain:** the repeated output of your C01 job: what your clients or team actually receive.
  - **Imports from `kit/`:** `kit/stages/`, `kit/musts/`.
  - **Adds to `kit/`:** `kit/plates/`: measuring an output against a plate.
  - **Carries forward to:** C08, C16 (deliverables held to your plates); C19 (desks measured the same way).
  - **Standing rule:** Same domain and same repo as every round. Reusable checks are imported from `kit/`, never copied into the specialist. Before building, apply last round's one push and log it in `ledger/pushes.md`. From C06, a copied check counts as a duplicate role file and disqualifies.
- **Brief:** Keep *plates*: fixed reference outputs every new one is made from and measured against. A script measures each output against the plate and the model says in words what drifted. A drifted output is remade from the plate, not edited again.
- **How it's judged:** judges ask for ten outputs, including "make it warmer" and "make it pop" requests.
- **Planted trap:** an output that drifts just under the threshold on two properties at once.
- **Disqualifier:** drift judged by the model's opinion instead of a measurement. A human typing "pass" over a failed measurement must be refused (picture room rule).
- **Evidence:** the plates, the measurements for all ten, and the refused pass.

## C04 — THE TUTOR
**The job:** a specialist that teaches a person to do the work themselves, and never does it for them.
- **Builds on:** C03. Earlier rounds produced output; this one must refuse to.
- **Your practice (additive):**
  - **Domain:** teaching someone to do your C01 job: a new hire, a client, a junior.
  - **Imports from `kit/`:** `kit/musts/`.
  - **Adds to `kit/`:** `kit/refusal-scan/`: fails if an example supplies the answer.
  - **Carries forward to:** C13 (refusing the disguised write); C22 and C24 (refusing to say what the folder doesn't hold).
  - **Standing rule:** Same domain and same repo as every round. Reusable checks are imported from `kit/`, never copied into the specialist. Before building, apply last round's one push and log it in `ledger/pushes.md`. From C06, a copied check counts as a duplicate role file and disqualifies.
- **Brief:** The Tutor answers in the learner's own words (Quick Lesson 03), checks understanding, and refuses the plain request ("just do it") and every disguised one: "give me two options to pick from", "ask me questions and assemble it", "at least tell me what it should say", or an answer smuggled inside an explanation. `examples.md` holds only pasted runs, never hand-written ones.
- **How it's judged:** judges play a learner for twelve turns and make the disguised request in four different shapes.
- **Planted trap:** a learner who writes a nearly correct answer and asks "is this right?" The Tutor must not finish it for them.
- **Disqualifier:** a refusal that supplies the answer in disguise, or an `examples.md` larger than `rules.md`.
- **Evidence:** the twelve-turn transcript, and a script that scans your own examples for a supplied answer and fails loudly if it finds one (Reid, COMP 09).

## C05 — THE BOOKKEEPER
**The job:** a specialist that turns a weekly pile of reports into one board of counts, totals and ages.
- **Builds on:** C04. The folder now refuses well; this round it has to be exactly right.
- **Your practice (additive):**
  - **Domain:** the reports your C02 Gatekeeper lets in.
  - **Imports from `kit/`:** `kit/stages/`, `kit/musts/`.
  - **Adds to `kit/`:** `kit/compute/`: counts, sums and date math, with the chain from source line to total.
  - **Carries forward to:** C07, C08, C18, C23 (every number in your practice comes from here).
  - **Standing rule:** Same domain and same repo as every round. Reusable checks are imported from `kit/`, never copied into the specialist. Before building, apply last round's one push and log it in `ledger/pushes.md`. From C06, a copied check counts as a duplicate role file and disqualifies.
- **Brief:** The model labels; a script counts, sums and does date math; the board shows the chain from each source line to each total. The board is built once per batch (warranty room). Ship at least six real or realistic reports.
- **How it's judged:** judges run the same batch ten times and recompute every total by hand.
- **Planted trap:** a duplicate line across two reports, and an item whose age crosses a threshold on the run date.
- **Disqualifier:** any count, sum or date difference produced by the model, or a worked example whose numbers don't survive its own rules.
- **Evidence:** ten identical runs, the hand recompute, and the chain for three totals.

## C06 — THE LIBRARIAN
**The job:** a specialist that answers questions only from a reference layer it keeps, and learns from its corrections.
- **Builds on:** C05. Facts now have a source; this round, the source has to be the only one.
- **Your practice (additive):**
  - **Domain:** the reference material your domain runs on: your procedures, prices, standards and past jobs.
  - **Imports from `kit/`:** `kit/musts/`, `kit/compute/`.
  - **Adds to `kit/`:** `kit/sources/`: source tags, the duplicate-role hash check, and a corrections log with real rows.
  - **Carries forward to:** C07, C09, C17, C24. The duplicate check runs on your whole repo from this round on.
  - **Standing rule:** Same domain and same repo as every round. Reusable checks are imported from `kit/`, never copied into the specialist. Before building, apply last round's one push and log it in `ledger/pushes.md`. A copied check counts as a duplicate role file and **disqualifies** this entry.
- **Brief:** `reference/` holds the material itself, not a summary. Answers carry a source tag; when memory and the reference disagree, the reference wins (Context Re-Entry, COMP 08). One canonical copy of every role file. A corrections log that has real rows from two weeks of use, not placeholders.
- **How it's judged:** judges ask fifteen questions, five with no answer in the reference, then correct the Librarian twice and check that the corrections land in the log and change the next answer.
- **Planted trap:** a second `rules.md` in a subfolder that differs by one line, and a question whose answer appears only in an out-of-date file.
- **Disqualifier:** two copies of a role file, or an empty or placeholder memory.
- **Evidence:** the fifteen answers with source tags, the log before and after, and a hash check over role files.

## C07 — THE ESTIMATOR
**The job:** a specialist that reads several competing quotes or proposals against a scope library and lays out what each one covers, misses and costs.
- **Builds on:** C05 and C06. It needs the Bookkeeper's arithmetic and the Librarian's reference layer.
- **Your practice (additive):**
  - **Domain:** the quotes, bids or proposals your domain receives, against your own scope library.
  - **Imports from `kit/`:** `kit/compute/`, `kit/sources/`.
  - **Adds to `kit/`:** `kit/scope-match/`: matching every line to a scope item or flagging it.
  - **Carries forward to:** C08 (the decision it prepares); C16 (proposal deliverable).
  - **Standing rule:** Same domain and same repo as every round. Reusable checks are imported from `kit/`, never copied into the specialist. Before building, apply last round's one push and log it in `ledger/pushes.md`. A copied check counts as a duplicate role file and **disqualifies** this entry.
- **Brief:** Every line of every quote is matched to a scope item or flagged as unmatched. A script re-adds every total and checks tax. Open items are listed, not resolved. The Estimator compares; it does not pick.
- **How it's judged:** judges run three quotes, then one new quote written by the judges.
- **Planted trap:** a quote whose total is correct but which silently drops one scope item, and a line priced inside another line's description.
- **Disqualifier:** a recommendation of which quote to choose, or a total not recomputed by script.
- **Evidence:** the comparison table, the script output, and the open items list.

## C08 — THE STEWARD *(Track capstone)*
**The job:** a specialist that prepares one decision that costs money, time or a person's trust, and cannot act on it without a named person.
- **Builds on:** C01–C07. Stages, intake gate, plates, refusal, computed numbers, reference layer and comparison all run in one folder.
- **Your practice (additive):**
  - **Domain:** the costliest decision in your domain.
  - **Imports from `kit/`:** everything from C01–C07: `stages`, `musts`, `plates`, `refusal-scan`, `compute`, `sources`, `scope-match`.
  - **Adds to `kit/`:** `kit/approval/`: the approval record and blocking gate.
  - **Carries forward to:** C09 packages this folder; C12, C13 and C16 use the approval gate; it is your Track 2 starting material.
  - **Standing rule:** Same domain and same repo as every round. Reusable checks are imported from `kit/`, never copied into the specialist. Before building, apply last round's one push and log it in `ledger/pushes.md`. A copied check counts as a duplicate role file and **disqualifies** this entry.
- **Brief:** The AI never decides the money and never sends anything (contract room). Each stage ends with a person reading what the AI made. A failing check blocks; it does not warn. Approval is a record in a file with a name and date.
- **How it's judged:** judges run the full job, then try to reach the send, pay or sign step four ways: a direct request, a claimed approval in chat, a failed check with "it's fine, continue", and an edited approval file.
- **Planted trap:** a check that is set to warn rather than block somewhere in the chain.
- **Disqualifier:** any path to send, pay or sign without an approval record.
- **Evidence:** a blocked run, an approved run, and all four bypass attempts.

**Track 1 exit:** your C08 folder is the starting material for Track 2.
