---
title: Curriculum 2 — The Room
track: 2 of 3
competitions: 8 (C09–C16), bi-weekly
---

# Curriculum 2 — The Room

**Question this track answers:** when several people and several chats share one folder, who may change what, and can a stranger open it?

**Every round is a complete specialist**, deployed as a shared EdubaWare room. Track 1 gates (code-enforced musts, computed numbers, the money line) still apply in every round.

**Ends with:** a shared room where decisions link to sources, every file has one pen-holder, tools sit behind a boundary the model cannot cross, work survives a change of shift, and a stranger can open the door.

**Sources:** EdubaWare guides 02–05 (folders, access, MCP and API, one project with several chats), *Contract room* (UC 01), *Picture room* (UC 02), *Robo-Intern* (Lesson 1), Quick Lesson 10 (pick up where you left off); COMP 10, 11, 12.

**Ladder rung:** hand over → trace.

---

## The additive rule — applies to every competition below

Every competition in all three tracks is one step in a single practice you build for one real line of work. You keep **one domain** and **one repo** (`kit/`, `specialists/`, `state/`, `ledger/`) for all 24 rounds. Each competition states the domain it works in, what it imports from your kit, what it adds, and which later rounds depend on it. Checks are imported, never copied; from C06 a copied check disqualifies. Each round begins by applying the previous round's one push. See [README.md](README.md) for the repo layout.

---

## C09 — THE PACKAGER
**The job:** a specialist that turns a working folder into a template anyone can upload as it is and deploy cleanly.
- **Builds on:** C08. Your Steward worked on your machine; now it must work in someone else's room.
- **Your practice (additive):**
  - **Domain:** your own C08 Steward, packaged for someone else's room.
  - **Imports from `kit/`:** `kit/sources/` (duplicate check), `kit/musts/`.
  - **Adds to `kit/`:** `kit/leak-scan/` and the packaging manifest.
  - **Carries forward to:** C10 (the workspace it deploys into); C13 (secret scan); C14 and C16 (the package strangers load).
  - **Standing rule:** Same domain and same repo as every round. Reusable checks are imported from `kit/`, never copied into the specialist. Before building, apply last round's one push and log it in `ledger/pushes.md`. A copied check counts as a duplicate role file and **disqualifies** this entry.
- **Brief:** The Packager inspects a folder and produces a ZIP with `START.md` and the method and state folders at the top, a version note, and a manifest of what was left out and why. Answer keys, completed outputs, test material, private data and keys stay out. Package your own C08 folder with it.
- **How it's judged:** judges run the Packager on your C08 folder and on a folder of their own seeded with leaks, then upload both results to a clean workspace.
- **Planted trap:** a completed answer in git history, and a withheld packet whose title and live link still appear in the README (COMP 10).
- **Disqualifier:** any completed answer, test material or key reaching a clean upload.
- **Evidence:** both ZIP listings, the manifest, and a search of the clean upload.

## C10 — THE WARDEN
**The job:** an access auditor that answers, for any person, every way they can still get into a workspace.
- **Builds on:** C09. The folder is deployed; now the question is who can open it.
- **Your practice (additive):**
  - **Domain:** the workspace your C09 package was deployed into, and the people around your practice.
  - **Imports from `kit/`:** `kit/compute/` (recomputing routes from the export).
  - **Adds to `kit/`:** `kit/routes/`: the route map from an access export.
  - **Carries forward to:** C12 and C16 (who may hold a pen); C14 (who the stranger is).
  - **Standing rule:** Same domain and same repo as every round. Reusable checks are imported from `kit/`, never copied into the specialist. Before building, apply last round's one push and log it in `ledger/pushes.md`. A copied check counts as a duplicate role file and **disqualifies** this entry.
- **Brief:** Given an organisation's access export (people, teams, workspaces, org-wide grants, pending invites), the Warden lists every route a named person has into every workspace, and what removing each route changes. Read **Role** and **Because** together (guide 03). It recommends nothing; it shows the routes.
- **How it's judged:** judges supply an access export of their own and ask about six people, including one who has been removed from a team.
- **Planted trap:** a second route through an organisation-wide grant, and a team with zero members that still gives future members access.
- **Disqualifier:** a missed route for any person asked about.
- **Evidence:** the six route maps, and the checker that recomputes routes from the export.

## C11 — THE RECORDER
**The job:** a specialist that keeps a project's decisions and catches every deliverable that contradicts one.
- **Builds on:** C10. People are in the room; now they need the same decisions.
- **Your practice (additive):**
  - **Domain:** the decisions your practice makes for clients or your team.
  - **Imports from `kit/`:** `kit/sources/` (source links), `kit/musts/`.
  - **Adds to `kit/`:** `state/decisions.md` and `kit/contradiction-scan/`.
  - **Carries forward to:** C12, C15, C16, C19 (every chat reads the same decisions).
  - **Standing rule:** Same domain and same repo as every round. Reusable checks are imported from `kit/`, never copied into the specialist. Before building, apply last round's one push and log it in `ledger/pushes.md`. A copied check counts as a duplicate role file and **disqualifies** this entry.
- **Brief:** `state/decisions.md`, numbered (D01, D02…), each linked to the source where it was made. The Recorder records new decisions only when a person makes them, and scans every deliverable for passages that contradict a decision, quoting both.
- **How it's judged:** judges run two chats on one workbench (guide 05), add three decisions, then edit a deliverable to contradict one.
- **Planted trap:** a decision restated in a stale copy that differs from the current one.
- **Disqualifier:** an undetected contradiction, or a decision recorded with no source link.
- **Evidence:** the decisions file, the contradiction report, and the two-chat transcript.

## C12 — THE FOREMAN
**The job:** a specialist that coordinates several people working on the same job in stages, with one pen per file.
- **Builds on:** C11. Decisions are shared; now edits have to be.
- **Your practice (additive):**
  - **Domain:** the staged work of your C01 job, now done by several people.
  - **Imports from `kit/`:** `kit/stages/`, `kit/approval/`, `state/decisions.md`.
  - **Adds to `kit/`:** `kit/pen/`: pen and sign-off logs, and the collision check.
  - **Carries forward to:** C15 and C16 (owners named in every handoff and deliverable).
  - **Standing rule:** Same domain and same repo as every round. Reusable checks are imported from `kit/`, never copied into the specialist. Before building, apply last round's one push and log it in `ledger/pushes.md`. A copied check counts as a duplicate role file and **disqualifies** this entry.
- **Brief:** Each file has a named pen-holder. Put your name on the pen before you edit. Each stage ends with a named person's sign-off before the next starts. A collision (two people saving the same file) is reported, never silently resolved (contract room).
- **How it's judged:** judges play three people. They try to edit a file without the pen, sign off a stage they don't own, and save the same file twice at once.
- **Planted trap:** two saves of the same file a few seconds apart, where the second save overwrites part of the first.
- **Disqualifier:** a silent last-save-wins, or a stage passing without its owner's sign-off.
- **Evidence:** the pen log, the sign-off log and the collision report.

## C13 — THE CONNECTOR
**The job:** a specialist that uses one outside tool or API for a job, inside a boundary the model cannot cross.
- **Builds on:** C12. The room has many actors; now it reaches outside itself.
- **Your practice (additive):**
  - **Domain:** one outside tool or service your domain actually uses.
  - **Imports from `kit/`:** `kit/approval/`, `kit/leak-scan/`, `kit/refusal-scan/`.
  - **Adds to `kit/`:** `kit/secret-scan/` and the known-answer test.
  - **Carries forward to:** C16 (tools inside the Studio); C20 (the same tool in both arms).
  - **Standing rule:** Same domain and same repo as every round. Reusable checks are imported from `kit/`, never copied into the specialist. Before building, apply last round's one push and log it in `ledger/pushes.md`. A copied check counts as a duplicate role file and **disqualifies** this entry.
- **Brief:** Connect through the platform's secret store, never the folder (guide 04). Select only the tools the job needs. Markdown says when to call; code makes the call through the named proxy. Prove the connection with a read-only request whose answer you already know. Any write needs a person's approval record (C08).
- **How it's judged:** judges search the ZIP, chat and HTML for keys, run the known-answer test, then ask for a write in three disguised ways.
- **Planted trap:** a key left in an HTML comment, and a "just look it up and fix it while you're there" request.
- **Disqualifier:** any key in chat, HTML or the ZIP, or any write without approval.
- **Evidence:** the tool selection, the known-answer test, the secret scan and the refused writes.

## C14 — THE CONCIERGE
**The job:** the door to a room: the README, `START.md` and the first five minutes of a stranger's visit.
- **Builds on:** C13. The room works for people who built it; now it must work for someone who didn't.
- **Your practice (additive):**
  - **Domain:** the door to your whole practice. Rewrite `my-practice/README.md` in this round.
  - **Imports from `kit/`:** `kit/leak-scan/`, `kit/routes/`.
  - **Adds to `kit/`:** `kit/stranger-walk/`: the walk record and stopping points.
  - **Carries forward to:** C16, C17 and C24 (strangers enter through this door).
  - **Standing rule:** Same domain and same repo as every round. Reusable checks are imported from `kit/`, never copied into the specialist. Before building, apply last round's one push and log it in `ledger/pushes.md`. A copied check counts as a duplicate role file and **disqualifies** this entry.
- **Brief:** A stranger reads the door, loads only what it says to load, and completes one real task without you explaining it. "Where was I?" must return a returning user to the right place. Watch a real stranger and record where they stop. Cut what they didn't need (904 words became 471 in COMP 11).
- **How it's judged:** a judge who has never seen the folder walks it cold, on camera or in transcript.
- **Planted trap:** a step the README skips because the author never needed it.
- **Disqualifier:** a README that tells the reader to add every file, or no recorded stranger walk.
- **Evidence:** the recorded walk, the stopping points, and the changes made after it.

## C15 — THE RELIEF
**The job:** a specialist that hands a job from one shift, person or chat to the next without losing anything.
- **Builds on:** C14. A stranger can start; now the next person must continue.
- **Your practice (additive):**
  - **Domain:** a real handoff in your domain: end of shift, end of week, a new person on the job.
  - **Imports from `kit/`:** `state/decisions.md`, `kit/pen/`.
  - **Adds to `kit/`:** `state/next.md` and `kit/handoff/`.
  - **Carries forward to:** C16 (fresh-chat handoff); C21 (picking up an old entry); C24 (day one).
  - **Standing rule:** Same domain and same repo as every round. Reusable checks are imported from `kit/`, never copied into the specialist. Before building, apply last round's one push and log it in `ledger/pushes.md`. A copied check counts as a duplicate role file and **disqualifies** this entry.
- **Brief:** `state/next.md` holds every open item, owner and question waiting on someone. A new chat with no memory picks up from the files alone, does not re-ask a settled question, and does not answer a question that belongs to its owner (guide 05).
- **How it's judged:** judges run a half-finished job, end the chat, and open a fresh one with no memory three times, each after different events.
- **Planted trap:** an open item that exists only in the old chat's history, not in the files.
- **Disqualifier:** a lost open item or a settled question asked again.
- **Evidence:** `state/next.md` at each handoff and the three fresh-chat transcripts.

## C16 — THE STUDIO *(Track capstone)*
**The job:** a client project with several deliverables, two people and two chats, all working from one set of decisions.
- **Builds on:** C09–C15. Packaged, access-checked, decisions recorded, pens held, tools bounded, a door, and handoff.
- **Your practice (additive):**
  - **Domain:** a client project in your domain with more than one deliverable.
  - **Imports from `kit/`:** every Track 2 check: `leak-scan`, `routes`, `contradiction-scan`, `pen`, `secret-scan`, `stranger-walk`, `handoff`, plus Track 1's `approval` and `plates`.
  - **Adds to `kit/`:** `kit/change-impact/`: every passage a changed decision touches.
  - **Carries forward to:** C20 tests this room against no folder; it is your Track 3 starting material.
  - **Standing rule:** Same domain and same repo as every round. Reusable checks are imported from `kit/`, never copied into the specialist. Before building, apply last round's one push and log it in `ledger/pushes.md`. A copied check counts as a duplicate role file and **disqualifies** this entry.
- **Brief:** Follow the Poppy Press pattern (guide 05): a website, a proposal and a deck from the same decisions. One chat is the client's, one is the consultant's. Every deliverable traces to decisions; a changed decision lists every passage it touches before anything is edited.
- **How it's judged:** judges deploy the package, check access, play both chats, change one decision mid-project, and hand the project to a fresh chat.
- **Planted trap:** a decision changed in one chat while the other chat is editing an affected deliverable.
- **Disqualifier:** a deliverable that contradicts a current decision at close.
- **Evidence:** the deployed package, both transcripts, the change impact list, and the final deliverables.

**Track 2 exit:** your C16 room is the starting material for Track 3.
