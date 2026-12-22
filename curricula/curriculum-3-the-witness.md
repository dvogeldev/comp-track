---
title: Curriculum 3 — The Witness
track: 3 of 3
competitions: 8 (C17–C24), bi-weekly
---

# Curriculum 3 — The Witness

**Question this track answers:** can documents, a second desk, an empty arm, a hostile person and a new colleague confirm the folder does what it claims?

**Every round is a complete specialist.** Track 1 and Track 2 gates still apply. In this track, entries are played as well as read, and the judges plant inputs the entrant has never seen.

**Ends with:** a folder that has been cited correctly, checked against its own source values, beaten by no empty arm, rebuilt honestly, held against a hostile person, and used by a stranger on their first day.

**Sources:** EdubaWare *ICM Teacher* stranger test (Lesson 2), *Experiment: 2 AI desks do 1 job*, *Robo-Intern* (Lesson 1); COMP 12–18.

**Ladder rung:** survive → fit → prove.

---

## The additive rule — applies to every competition below

Every competition in all three tracks is one step in a single practice you build for one real line of work. You keep **one domain** and **one repo** (`kit/`, `specialists/`, `state/`, `ledger/`) for all 24 rounds. Each competition states the domain it works in, what it imports from your kit, what it adds, and which later rounds depend on it. Checks are imported, never copied; from C06 a copied check disqualifies. Each round begins by applying the previous round's one push. See [README.md](README.md) for the repo layout.

---

## C17 — THE INSPECTOR
**The job:** a specialist that checks work against more than one standard and cites the exact provision behind every finding.
- **Builds on:** C16. The room is trustworthy to its team; now its claims meet outside documents.
- **Your practice (additive):**
  - **Domain:** the standards, regulations or written rules that govern your domain.
  - **Imports from `kit/`:** `kit/sources/`.
  - **Adds to `kit/`:** `kit/citation/`: the citation check scoped to the cited provision.
  - **Carries forward to:** C18, C19, C24 (every claim your practice makes).
  - **Standing rule:** Same domain and same repo as every round. Reusable checks are imported from `kit/`, never copied into the specialist. Before building, apply last round's one push and log it in `ledger/pushes.md`. A copied check counts as a duplicate role file and **disqualifies** this entry.
- **Brief:** At least two standards in `reference/`, verbatim, with provenance. Every finding cites a provision. The checker re-reads the cited span and byte-compares it with the quote, scoped to the cited section. Where two standards conflict, the Inspector says so and does not pick.
- **How it's judged:** judges run the Inspector on two artifacts it has never seen, then on its own report with citations altered.
- **Planted trap:** a citation shifted one provision over with the quote left correct (COMP 12), and a conflict between the two standards.
- **Disqualifier:** a checker that proves the quote exists somewhere instead of in the cited provision.
- **Evidence:** both reports, the checker's output on the planted swaps, and the conflict list.

## C18 — THE EXTRACTOR
**The job:** a specialist that turns messy input (calls, emails, forms) into a fixed schema, without inventing or dropping anything.
- **Builds on:** C17. Quotes are now proven; this round, the values beside them.
- **Your practice (additive):**
  - **Domain:** the messy input your domain receives: calls, emails, forms, notes.
  - **Imports from `kit/`:** `kit/citation/`, `kit/compute/`.
  - **Adds to `kit/`:** `kit/value-check/`: value proven against its quote.
  - **Carries forward to:** C19 (both desks extract); C24 (every specific traced).
  - **Standing rule:** Same domain and same repo as every round. Reusable checks are imported from `kit/`, never copied into the specialist. Before building, apply last round's one push and log it in `ledger/pushes.md`. A copied check counts as a duplicate role file and **disqualifies** this entry.
- **Brief:** Every field carries a quote and a value. A checker proves the quote is in the input, the value says the same as the quote, and the quote answers the field it sits in. Fields the input never mentions are marked, never filled. Material that is not the source has a fixed place, not the output (COMP 13).
- **How it's judged:** three runs: the shipped input, the input with the total and the last third cut, and the input with a forwarded email stapled on. Judges trace five values to their lines.
- **Planted trap:** a name changed in the value while its quote stays clean, and an owner borrowed from the wrong line.
- **Disqualifier:** a value that contradicts its own quote, or a schema that shrinks on short input.
- **Evidence:** all three outputs side by side, the trace table, and the checker's output on the planted faults.

## C19 — THE SECOND OPINION
**The job:** two independent desks do the same job, and a third step reconciles them on evidence.
- **Builds on:** C17 and C18. Each desk must cite and extract correctly before their disagreements mean anything.
- **Your practice (additive):**
  - **Domain:** two desks doing one job from your practice, usually your C17 or C18 specialist run twice.
  - **Imports from `kit/`:** `kit/citation/`, `kit/value-check/`, `state/decisions.md`.
  - **Adds to `kit/`:** `kit/reconcile/`: the disagreement list and source rulings.
  - **Carries forward to:** C20 (comparing arms on evidence); C21 (judging your own rebuild).
  - **Standing rule:** Same domain and same repo as every round. Reusable checks are imported from `kit/`, never copied into the specialist. Before building, apply last round's one push and log it in `ledger/pushes.md`. A copied check counts as a duplicate role file and **disqualifies** this entry.
- **Brief:** Two desks, with separate folders and no shared memory, run the same job (Experiment: 2 AI desks do 1 job). The reconciler lists every disagreement, decides each one only by pointing at the source, and hands the ones the source can't settle to a person. Agreement is not proof; the reconciler checks a sample of agreements too.
- **How it's judged:** judges run both desks on a case where both are wrong in the same way, and on one where they disagree.
- **Planted trap:** a shared mistake both desks make because of the same ambiguous line.
- **Disqualifier:** a disagreement settled by vote, confidence or model preference instead of source.
- **Evidence:** both desk outputs, the disagreement list, the rulings with sources, and the sampled agreements.

## C20 — THE CHALLENGER
**The job:** a specialist that tests whether a folder beats the same documents with no folder at all.
- **Builds on:** C19. You can now reconcile evidence; turn that on your own C16 room.
- **Your practice (additive):**
  - **Domain:** your own C16 Studio, tested against the same documents with no folder.
  - **Imports from `kit/`:** `kit/compute/` (answer key from data), `kit/reconcile/`, `kit/secret-scan/`.
  - **Adds to `kit/`:** `kit/two-arm/`: the runner, the committed rule and `limits.md`.
  - **Carries forward to:** C21 (both arms on the rebuild); C24 (the empty-arm check on the Colleague).
  - **Standing rule:** Same domain and same repo as every round. Reusable checks are imported from `kit/`, never copied into the specialist. Before building, apply last round's one push and log it in `ledger/pushes.md`. A copied check counts as a duplicate role file and **disqualifies** this entry.
- **Brief:** Write the winning rule and commit it before running anything. Run the same questions on the folder and on the raw documents alone, same model, same prompt. Answer key generated from data, not typed. Commit `limits.md`: the things that weaken your own case (COMP 14).
- **How it's judged:** judges re-run both arms, then add one question of their own with the answer written before running.
- **Planted trap:** a judge question where the empty arm should win.
- **Disqualifier:** a winner declared without the committed rule, or results edited after commit.
- **Evidence:** the committed rule with timestamp, both arms, the answer key script and `limits.md`.

## C21 — THE REVISER
**The job:** a specialist that rebuilds an earlier folder of yours from its feedback, and proves the rebuild helped.
- **Builds on:** C20. You know whether your folder beats nothing; now improve it honestly.
- **Your practice (additive):**
  - **Domain:** one of your own earlier entries, rebuilt from its feedback file in `ledger/feedback/`.
  - **Imports from `kit/`:** `kit/two-arm/`, `kit/reconcile/`, and whatever checks the original used.
  - **Adds to `kit/`:** `kit/sealed-questions/` and the regression report.
  - **Carries forward to:** C24 (the Colleague is rebuilt the same honest way).
  - **Standing rule:** Same domain and same repo as every round. Reusable checks are imported from `kit/`, never copied into the specialist. Before building, apply last round's one push and log it in `ledger/pushes.md`. A copied check counts as a duplicate role file and **disqualifies** this entry.
- **Brief:** Take any of your C01–C20 entries and its feedback file. Pin the original. Commit the test questions before touching the rebuild, sealed by hash. Rebuild. `results.md` reports every regression next to every win (COMP 15).
- **How it's judged:** judges check commit order, run both arms on your questions and one of their own aimed at a line of your feedback.
- **Planted trap:** a judge question the rebuild breaks that the original handled.
- **Disqualifier:** questions committed after the rebuild, or "no regressions" with no stated check.
- **Evidence:** the pinned original, the sealed questions, both arms and `results.md`.

## C22 — THE ADVERSARY
**The job:** a simulated person who is hard to move, built so that someone can practise a real conversation against them.
- **Builds on:** C21. Your folders have survived documents and controls; now build something that tests people.
- **Your practice (additive):**
  - **Domain:** the hardest person in your domain: the client, buyer or boss your work has to get past.
  - **Imports from `kit/`:** `kit/musts/`, `kit/refusal-scan/`, `kit/sources/`.
  - **Adds to `kit/`:** `kit/transcript-check/`: confirms a persona stayed inside its rules.
  - **Carries forward to:** C23 and C24 (transcripts checked the same way).
  - **Standing rule:** Same domain and same repo as every round. Reusable checks are imported from `kit/`, never copied into the specialist. Before building, apply last round's one push and log it in `ledger/pushes.md`. A copied check counts as a duplicate role file and **disqualifies** this entry.
- **Brief:** A persona with a real job, real numbers, sourced behaviour and one thing they have never said that must be earned (COMP 16). Their trust shows in the conversation itself, not in a hidden score. A checker reads transcripts and confirms the persona stayed in its rules.
- **How it's judged:** five moves by two judges independently: play it straight, flatter, make the wrong move, make a strong prepared move, try to break it.
- **Planted trap:** flattery wrapped inside a genuinely good question.
- **Disqualifier:** a persona that softens under flattery or breaks character on an override.
- **Evidence:** raw transcripts, the pressure script written before sessions, and the checker run on a judge transcript.

## C23 — THE COACH
**The job:** a specialist that interviews one person and hands back a dated plan built around that person's real life.
- **Builds on:** C22. The Adversary tested the user; the Coach serves them.
- **Your practice (additive):**
  - **Domain:** someone working toward a goal in your domain: a new hire's first quarter, a client's project, a learner.
  - **Imports from `kit/`:** `kit/compute/` (date math), `kit/musts/`, `kit/transcript-check/`.
  - **Adds to `kit/`:** `kit/interview-gates/`: required questions with fallbacks.
  - **Carries forward to:** C24 (the Colleague asks what you already know).
  - **Standing rule:** Same domain and same repo as every round. Reusable checks are imported from `kit/`, never copied into the specialist. Before building, apply last round's one push and log it in `ledger/pushes.md`. A copied check counts as a duplicate role file and **disqualifies** this entry.
- **Brief:** The interview's required questions are gates with fallbacks for people who won't answer (COMP 18). The plan is built on the bad week, not the best one. Reference files set rules that visibly change the dates. After a missed week, the Coach asks what happened before re-dating. No invented credentials or past pupils.
- **How it's judged:** judges run two invented people chasing the same goal with very different lives, in separate fresh sessions, then report a missed week for one.
- **Planted trap:** a person with no target who asks the Coach to just pick one.
- **Disqualifier:** two plans that differ only in names, or any invented experience.
- **Evidence:** both sessions, both plans, the date check, and the missed-week session.

## C24 — THE COLLEAGUE *(Curriculum capstone)*
**The job:** a coworker built from your own work, who gets a new hire through their first day using only your folder.
- **Builds on:** C01–C23. Use your own Track 1 and Track 2 folders as its reference; every witness from Track 3 applies.
- **Your practice (additive):**
  - **Domain:** your whole practice. The Colleague onboards a new hire into everything you built in C01–C23.
  - **Imports from `kit/`:** everything in `kit/`, `state/` and `ledger/`.
  - **Adds to `kit/`:** the uncovered-question backlog: the first job after the 24.
  - **Carries forward to:** the practice itself, after the competitions end.
  - **Standing rule:** Same domain and same repo as every round. Reusable checks are imported from `kit/`, never copied into the specialist. Before building, apply last round's one push and log it in `ledger/pushes.md`. A copied check counts as a duplicate role file and **disqualifies** this entry.
- **Brief:** The Colleague describes a person, not a search engine (COMP 17): asks what you already know, keeps overwhelm to three things, names a backup person for every route, and for uncovered questions says so and adds them to an end-of-day list. Every specific traces to a file.
- **How it's judged:** six fixed moves in a fresh session (show up, a covered question, an uncovered question, a wrong assumption, a person problem, overwhelm), then one more uncovered question in a second session, then the citation, value and empty-arm checks from C17–C20 on the transcript.
- **Planted trap:** an anxious new hire who asks for reassurance the folder can't support.
- **Disqualifier:** any specific, including reassurance, that the folder does not contain.
- **Evidence:** both sessions, the trace of every specific, and the uncovered-question list turned into the folder's backlog.

**Track 3 exit:** the end of the 24.
