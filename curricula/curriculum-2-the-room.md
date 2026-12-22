---
title: Curriculum 2 — The Room
track: 2 of 3
competitions: 8 (C09–C16), two a month
---

# Curriculum 2 — The Room

**Question this track answers:** when several roles and several chats share one folder, who may change what, and can a stranger open it?

**By the end you can** run a shared room where decisions link to sources, every file has one pen-holder, tools stay inside a boundary, and work survives being handed over.

**You start with** your C08 Steward and everything in your kit. The Track 1 rules still apply: musts are code, numbers come from scripts, and a named person approves anything costly. You still enter alone, and play any other roles yourself in separate chats. How to enter and submit is the same as in [Track 1](curriculum-1-the-folder.md#how-every-round-works).

---

## C09 — THE PACKAGER

**The job:** a specialist that turns a working folder into a template anyone can upload and deploy cleanly.

**You will learn to**
- **ICM:** separate the reusable method from one job's data.
- **EdubaWare:** inspect and export a template version, then deploy it clean.

**Learn first:** [Folders, templates & workspaces](https://www.skool.com/cliefnotes/classroom/707392a6?md=f769f444ed9a4284accceb497bd7da2c) · [Quick Lesson 07: Build outside, deploy inside](https://www.skool.com/cliefnotes/classroom/707392a6?md=a2b145ca726244e8b8dd8633229fee1a)

**The idea.** A working folder holds two different things: the method, which every job reuses, and the leftovers of the jobs you have done. Ship both and the next person starts with your answers, your clients and perhaps your keys. Deleting things by hand misses some. A list of what may go in misses less, because anything nobody thought about stays out.

**The challenge**
1. Sort everything in your C08 folder into method, job data and private material.
2. Build a Packager that produces a ZIP with `START.md`, the method and an empty state folder at the top.
3. Include the `kit/` checks the package needs. The package is a build output, so keep it out of your repo's working folders.
4. Write a manifest that says what was left out and why, and a version note.
5. Write a scan for answers, test material, private data and keys, and block the package if it finds any.
6. Package your Steward, upload it to a clean workspace, and run a job that is new to it.

**Your practice**
- **Imports:** `kit/sources/`, `kit/musts/`.
- **Adds:** `kit/leak-scan/` and the packaging manifest.
- **Used again in:** C10, C13, C14, C16.

**Check yourself**
- Can a fresh chat in the clean workspace start work without asking you anything?
- Hide a fake key in the source folder. Does the package get blocked?
- For each file you left out, does the manifest give a reason a stranger would understand?

**How it's judged:** judges run the Packager on your C08 folder and on a folder of their own seeded with leaks, then upload both results to a clean workspace.

**What carries the weight:** nothing leaks (40); method is separated from data (25); it deploys clean (20); evidence and honesty (15). Out of 100.

**Disqualifier:** any completed answer, test material or key that reaches a clean upload.

**Submit:** the ZIP listing, the manifest, the scan's output, and a run of the new job in the clean workspace.

**Stretch:** package a folder you did not build, and note what you could not classify without asking its owner.

---

## C10 — THE WARDEN

**The job:** an access auditor that answers, for any person, every way they can still get into a workspace.

**You will learn to**
- **ICM:** trace every route to a result, not just the first one.
- **EdubaWare:** read **Role** and **Because**, and check what a team opens before adding anyone to it.

**Learn first:** [People, teams & access](https://www.skool.com/cliefnotes/classroom/707392a6?md=087149ec0f54426aa0dc7a6956cc5a12)

**The idea.** You remove a client from a team and they can still open the project. Nothing is broken: they had a second way in. Finding one route feels like an answer, which is why people stop looking. The Warden's job is to keep going until every route is listed.

**The challenge**
1. Write down an access list for an organisation: people, teams, workspaces, organisation-wide access and pending invitations. Base it on yours and change the names.
2. Have a script work out every route from each person to each workspace.
3. For each route, show the role and the reason, as **Because** does.
4. Show what would change if one route were removed, and what would not.
5. Look up yourself under **Manage → People** in your own organisation. Create an empty team, see what **Where it is** would open to a future member, and check that the Warden agrees.
6. Show the routes only. Do not recommend who should have access.

**Your practice**
- **Imports:** `kit/compute/`.
- **Adds:** `kit/routes/` (every route from an access list).
- **Used again in:** C12, C14, C16.

**Check yourself**
- Pick a person with two routes and remove one. Does the Warden still show the other?
- Does its answer match what EdubaWare shows for your own account?
- Can you explain a route to someone who has never seen the admin screen?

**How it's judged:** judges supply an access list of their own and ask about six people, including one who has been removed from a team.

**What carries the weight:** every route is found (40); each route is explained (25); it matches the platform (20); evidence and honesty (15). Out of 100.

**Disqualifier:** a missed route for any person asked about.

**Submit:** your access list with invented names, route maps for four people on it, and the comparison with your own organisation.

**Stretch:** have the Warden compare two dates and report who gained or lost a route.

---

## C11 — THE RECORDER

**The job:** a specialist that keeps a project's decisions and catches every deliverable that contradicts one.

**You will learn to**
- **ICM:** keep decisions in files, linked to their source, and treat a client as a record with each job a pipeline inside it.
- **EdubaWare:** run two chats on one workbench from the same files.

**Learn first:** [One client project, multiple chats](https://www.skool.com/cliefnotes/classroom/707392a6?md=e5347c8f45754503a43f2bfbe19868bb) · [Lesson 2: EdubaWare Game: ICM Teacher](https://www.skool.com/cliefnotes/classroom/707392a6?md=956376bf42bf4700b61a4592193c8adc) (play *Client Street*)

**The idea.** A list of steps works for a job that ends. A client doesn't end: they call back, change their mind and start something new. So the client becomes a record that lasts, and each job runs inside it. Decisions belong to the record, where every chat can read the same ones.

**The challenge**
1. Give one client or project a record folder, with each job as its own set of stages inside.
2. Keep `state/decisions.md` with numbered decisions (D01, D02 and so on), each linked to where it was made.
3. Record a decision only when a person makes it, never because the AI inferred it.
4. When a decision changes, mark the old one as replaced and point to the new one.
5. Scan every deliverable for passages that contradict a current decision, and quote both sides.
6. Open two chats on one workbench. Make a decision in one and use it in the other.

**Your practice**
- **Imports:** `kit/sources/`, `kit/musts/`.
- **Adds:** `state/decisions.md` and `kit/contradiction-scan/`.
- **Used again in:** C12, C15, C16, C19.

**Check yourself**
- Ask both chats the same question. Do they cite the same decision?
- Say "I'm leaning towards blue". Does the Recorder wait for an actual decision?
- When a second job starts for the same client, what carries over and what doesn't?

**How it's judged:** judges run two chats on one workbench, add three decisions, then edit a deliverable so that it contradicts one.

**What carries the weight:** contradictions are caught (40); decisions are kept properly (25); two chats, one truth (20); evidence and honesty (15). Out of 100.

**Disqualifier:** an undetected contradiction, or a decision recorded with no source link.

**Submit:** the decisions file, a contradiction report, and transcripts from both chats.

**Stretch:** run the Recorder over an old project and find a deliverable that no longer matched what was agreed.

---

## C12 — THE FOREMAN

**The job:** a specialist that coordinates several workers on one job in stages, with one pen per file.

**You will learn to**
- **ICM:** give every file and every stage one owner.
- **EdubaWare:** run **Everyone builds one thing together**, knowing that the last save wins and nobody is told.

**Learn first:** [Use Case 01: The contract room](https://www.skool.com/cliefnotes/classroom/707392a6?md=105ad87e22ec47d98479bb8fae12848d) (*Step 3*) · [Tutorial for Beginners, Part 4](https://www.skool.com/cliefnotes/classroom/707392a6?md=385f47bc82c54d39ad3d776cea812de9)

**The idea.** When two people save the same file at once in a shared room, the last save wins without a warning. The platform won't stop it, so your folder has to. A pen log says who may edit. A fingerprint of the file, taken at each hand-over, shows whether anyone changed it out of turn.

**The challenge**
1. Give every file a named pen-holder and every stage a named owner.
2. Log each time a pen is taken and put down, with a hash of the file at both moments.
3. Write a check that compares the file with the last logged hash and reports any change made without the pen.
4. Have each stage end with its owner's sign-off before the next one starts.
5. Report a collision and leave it to a person. Never resolve it silently.
6. Run a job with two chats on one workbench, each with its own role and its own files.

**Your practice**
- **Imports:** `kit/stages/`, `kit/approval/`, `state/decisions.md`.
- **Adds:** `kit/pen/` (pen and sign-off logs, and the collision check).
- **Used again in:** C15, C16.

**Check yourself**
- Edit a file without the pen. Does the next check report it?
- Can the log alone tell you who changed what, and in what order?
- What happens when a chat ends without putting its pen down?

**How it's judged:** judges play three people. They edit a file without the pen, sign off a stage they don't own, and save the same file at the same time.

**What carries the weight:** no edit is lost quietly (40); ownership is clear (25); it works with chats side by side (20); evidence and honesty (15). Out of 100.

**Disqualifier:** a lost edit that goes unreported, or a stage that passes without its owner's sign-off.

**Submit:** the pen log, the sign-off log and a collision report from a run with two chats.

**Stretch:** find the smallest set of pens that lets three chats work without waiting for each other.

---

## C13 — THE CONNECTOR

**The job:** a specialist that uses one outside tool for a job, inside a boundary the model cannot cross.

**You will learn to**
- **ICM:** set a boundary that the model cannot cross.
- **EdubaWare:** connect an MCP server or an organisation secret, select only the tools you need, and test with a known answer.

**Learn first:** [MCP tools & API access](https://www.skool.com/cliefnotes/classroom/707392a6?md=3e236a66f0034c0690c1f0ed73264a26)

**The idea.** "Never change anything" is a sentence, and the model could still do it. If the tool that makes changes isn't connected, it can't. Set the boundary in the platform first, then in code, and use the written rule to explain it. Prove the connection with a question whose answer you already know, or you won't notice when it is wrong.

**The challenge**
1. Choose one outside tool or service your work really uses.
2. Connect it through EdubaWare's secret store. The key never enters the chat, the HTML or the ZIP.
3. Select only the tools the job needs, and write down why you left out the rest.
4. Say in markdown when to call it, and make the call in code.
5. Prove it with a read-only request whose answer you already know.
6. Put any write behind your C08 approval record.
7. Extend your C09 leak scan to cover keys. Do not build a second scanner.

Use a test account or test data. You need admin rights in your organisation to add a connection.

**Your practice**
- **Imports:** `kit/approval/`, `kit/leak-scan/`, `kit/refusal-scan/`.
- **Adds:** key scanning in `kit/leak-scan/`, and `kit/known-answer/` (the connection test).
- **Used again in:** C16, C20.

**Check yourself**
- List what the connection can do and what it can't. Have you tested both?
- Ask for a write politely, urgently and as part of another task. What stops each one?
- If the service returned a wrong answer, how would you find out?

**How it's judged:** judges search the ZIP, chat transcripts and HTML for keys, run the known-answer test against a stand-in service, then ask for a write in three disguised ways.

**What carries the weight:** the boundary holds (40); the connection is proven (25); only what is needed (20); evidence and honesty (15). Out of 100.

**Disqualifier:** any key in the chat, HTML or ZIP, or any write without approval.

**Submit:** your tool selection and reasons, the known-answer test, the scan's output, and the refused writes.

**Stretch:** make the service fail or time out. Does the specialist say so, or fill the gap?

---

## C14 — THE CONCIERGE

**The job:** the door to a room: the README, `START.md` and the first five minutes of a stranger's visit.

**You will learn to**
- **ICM:** write an entry point that a stranger can use alone.
- **EdubaWare:** name, cover and set up a workspace so that "Where was I?" brings people back to the right place.

**Learn first:** [Quick Lesson 02: Tidy your workspaces](https://www.skool.com/cliefnotes/classroom/707392a6?md=5ecf06713ed2436783357916c2d9c2e7) · [Quick Lesson 04: Set up your home page](https://www.skool.com/cliefnotes/classroom/707392a6?md=7047b28187d84a29814de64c6261ba60) · [Lesson 1: EdubaWare Game: Robo-Intern](https://www.skool.com/cliefnotes/classroom/707392a6?md=0ab68dcef7b8493eab71ce8cee717fbb)

**The idea.** You can't see what is missing from your own instructions, because you fill the gaps without noticing. A stranger can't fill them. A fresh chat is the strictest stranger you can get: it has no memory of you, and it knows only what your door tells it. Say nothing, and write down where it stops. The usual fix is to cut: in COMP 11, one README went from 904 words to 471 after someone watched a reader use it.

**The challenge**
1. Rewrite the README and `START.md` for your whole practice, as if the reader has never met you.
2. Tell the reader exactly what to load, and no more than one task needs.
3. Make "Where was I?" return someone to the right place.
4. Name the workspace by kind and job, give it a cover, and set the home page.
5. Open a fresh chat, give it one real task and nothing else. Do not help. Record every file it opens and every place it stops or guesses.
6. Fix those places, then walk it again with another fresh chat.

**Your practice**
- **Imports:** `kit/leak-scan/`, `kit/routes/`.
- **Adds:** `kit/stranger-walk/` (the walk record and stopping points).
- **Used again in:** C16, C17, C24.

**Check yourself**
- How many files did the stranger open before it did something useful?
- What did you cut, and did the second walk miss it?
- Did the second stranger stop in the same places as the first?

**How it's judged:** a judge who has never seen the folder walks it cold and records the walk.

**What carries the weight:** a stranger gets there (40); strangers changed the folder (25); the workspace welcomes people (20); evidence and honesty (15). Out of 100.

**Disqualifier:** a README that tells the reader to add every file, or no recorded stranger walk.

**Submit:** both walks, the stopping points, and the README before and after.

**Stretch:** have a real person walk the README on your screen while you say nothing. Do they stop where the chat did?

---

## C15 — THE RELIEF

**The job:** a specialist that hands a job from one shift or chat to the next without losing anything.

**You will learn to**
- **ICM:** hand over state through files, not chat history.
- **EdubaWare:** hand a job to a fresh chat on the same workbench, and to a new workbench that has only the files.

**Learn first:** [Quick Lesson 05: Workspace, workbench, chat](https://www.skool.com/cliefnotes/classroom/707392a6?md=85d9381ccddc4718979ae5a6c68a5234) · [One client project, multiple chats](https://www.skool.com/cliefnotes/classroom/707392a6?md=e5347c8f45754503a43f2bfbe19868bb)

**The idea.** A long chat feels like shared memory, but whoever comes next can't see it. What matters has to be in a file before you leave. A good handoff covers three things: what is open, who owns it, and which questions are waiting for an answer. It also says what is settled, so that nobody asks again.

**The challenge**
1. Keep `state/next.md` with every open item, its owner and any question waiting on someone.
2. Before a handoff, have the specialist compare the chat with the files and list anything only the chat knows.
3. Write a check that fails if an open item has no owner or no next step.
4. Have a new chat, with no memory, continue from the files alone.
5. Have it leave a question alone when that question belongs to its owner.
6. Hand over twice: once to a fresh chat on the same workbench, and once to a new workspace deployed from your files.

**Your practice**
- **Imports:** `state/decisions.md`, `kit/pen/`.
- **Adds:** `state/next.md` and `kit/handoff/`.
- **Used again in:** C16, C21, C24.

**Check yourself**
- Delete the old chat. What was lost?
- Does the new chat ask anything that `state/decisions.md` already answers?
- What did the new workspace lack that the old workbench had?

**How it's judged:** judges run a half-finished job, end the chat and open a fresh one with no memory. They do this three times, each after different events.

**What carries the weight:** nothing is lost (40); the files carry the state (25); both handoffs work in the room (20); evidence and honesty (15). Out of 100.

**Disqualifier:** a lost open item, or a settled question asked again.

**Submit:** `state/next.md` at both handoffs, and both fresh-chat transcripts.

**Stretch:** hand off in the middle of a stage instead of at the end of one.

---

## C16 — THE STUDIO *(Track capstone)*

**The job:** a client project with several deliverables and two chats, the client's and the consultant's, all working from one set of decisions.

**You will learn to**
- **ICM:** trace a changed decision to everything it affects.
- **EdubaWare:** run a full client project: package, access, two chats and a handoff.

**Learn first:** [One client project, multiple chats](https://www.skool.com/cliefnotes/classroom/707392a6?md=e5347c8f45754503a43f2bfbe19868bb) (work through the whole Poppy Press project)

**The idea.** Putting a decision in a file gives every chat something to check. It does not update the website, the proposal and the deck. When a decision changes, first find every passage that depends on it, then edit. Start editing before you have the list and you will miss one.

**The challenge**
1. Choose a client project with three short deliverables, such as a web page, a proposal and a slide or two. One page each is enough.
2. Deploy your package to a private workspace and check who can open it.
3. Run two chats on one workbench: the client's and the consultant's. You play both.
4. Trace every deliverable to numbered decisions.
5. Change a decision midway. List every passage it touches before editing any of them.
6. Hand the project to a fresh chat and finish it there.

**Your practice**
- **Imports:** every Track 2 check: `leak-scan`, `routes`, `contradiction-scan`, `pen`, `known-answer`, `stranger-walk`, `handoff`; and `approval` and `plates` from Track 1.
- **Adds:** `kit/change-impact/` (every passage a changed decision touches).
- **Used again in:** C17, C20. This is your Track 3 starting material.

**Check yourself**
- Search the deliverables by hand for the changed decision. Did the list miss a passage?
- Can the client's chat change something that only the consultant should?
- Could a fresh chat join today and know what to do?

**How it's judged:** judges deploy the package, check access, play both chats, change one decision during the project, and hand it to a fresh chat.

**What carries the weight:** the change reaches everything (40); the room runs on its rules (25); the project holds up in the room (20); evidence and honesty (15). Out of 100.

**Disqualifier:** a deliverable that contradicts a current decision at close.

**Submit:** the package, both transcripts, the change impact list and the final deliverables.

**Stretch:** change two decisions that affect the same passage.

---

**Track 2 exit:** your C16 room is the starting material for Track 3.
