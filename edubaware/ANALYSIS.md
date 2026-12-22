---
title: EdubaWare and ICM — what it is, how it is used, how it fits the method
compiled_from: 29 posts, Skool classroom 707392a6
method: Interpretable Context Methodology (Van Clief & McDermott, arXiv:2603.16021, MIT)
---

# EdubaWare and ICM

*A reading of the 29 classroom posts in this folder. Claims about the product are cited to the post they came from; the mapping to ICM is analysis, not something the product states about itself.*

One correction up front: the method is **Interpretable** Context Methodology, not "interpreted". The posts say so twice, in the same sentence as the credit line — "ICM (Interpretable Context Methodology) was created by Jake Van Clief and David McDermott" (`15-use-case-01-the-contract-room.md`, `28-lesson-1-edubaware-game-robo-intern.md`).

## 1. What EdubaWare is

**One sentence:** a place to put an ICM folder so that several people and an AI can work in it at once, instead of everyone keeping a private copy (`06-what-is-edubaware-why-should-i-use-it.md`).

Concretely, from the posts:

- **It is a hosted runtime for a folder, not a chat product.** You upload the folder as a ZIP; the folder becomes a workspace; people are invited into it. "Say you've got a folder that works for you. How do you get three other people working in it without sending everybody a new copy every time something changes?" (`06`).
- **The folder, not the prompt, is the unit of deployment.** The ZIP must have `START.md` and folders such as `method/` and `state/` at the top level (`02-folders-templates-workspaces.md`). That is a shape, and the product depends on it being respected.
- **It is organisational, not personal.** There is an org with People, Teams, Invites, roles, seats, a landing page, org secrets and MCP servers (`03`, `04`, `21`). ICM was a folder you ran yourself; this is that folder with an admin console.
- **It has a versioned factory.** Studio holds templates and their versions; a workspace is deployed from a template at a named version, and a version can be promoted so new workbenches start on it while existing ones keep their files (`02`).
- **It is collaborative in the literal sense.** A "room", follow-the-leader screen following, one shared chat, one copy of every file (`24`, `27`).
- **It is young.** "EdubaWare is in alpha, so your screen may look a little different from mine" (`27-live-session-1-hour-1-room-version-7.md`).
- **Made by** Jake Van Clief, David McDermott and Matthew Creamer (`11`, `15`, `16`, `28`, `29`) — the first two are also ICM's authors. EdubaWare is, in effect, ICM's reference implementation, and the classroom says as much by teaching the method inside the product ("Learn ICM With a Teacher in Your Chat", `08`–`10`).

## 2. How it is used

### The object model (three nested containers)

From `22-quick-lesson-05-workspace-workbench-chat.md`:

| Level | What it is | Who controls it |
|---|---|---|
| **Workspace** | the card on your home page; the deployed job | audience, roles, template version, MCP grants |
| **Workbench** | the folder people actually change | how many each person gets, shared or per-person |
| **Chat** | the conversation inside a workbench | one or many per workbench |

The test the post gives is worth keeping: "open the workbench and you land back in your chat. A new chat is still the same workbench." Chats are disposable; the workbench is the state.

### The setup path

1. **Build outside, deploy inside** (`23`): build and test the folder on your own machine in VS Code, then upload it as one ZIP — "it goes in exactly as you built it".
2. **Upload as a template** in Studio, wait for *Ready*, or reuse the name to add a version (`02`).
3. **Deploy a workspace**: pick template + version, name it, choose the audience (*Only people you add* vs the whole org), then choose the workbench mode (`02`, `05`).
4. **Grant tools** if the job needs them: MCP servers with a hand-picked tool list, or an API via an org secret and a proxy (`04`).
5. **Work in the chat**, attached files with `+`, and come back with "Where was I?" (`01`, `16`, `25`, `28`).

### The three workbench modes (and what they are for)

`11-tutorial-for-beginners-part-4.md` runs one template — a quote writer for a fictional painter — all three ways, and each produces the same numbers for the same job ($2,429.28 for 12 Birch Lane):

- **A fresh desk per run** — every job gets its own workbench, nothing leaks between jobs.
- **Everyone builds one thing together** — one workbench, a chat each, everyone filling in one job file.
- **One guided conversation** — one workbench, one chat, everyone sees everything.

### Governance in practice

- **Access is per person and explained, not guessed**: the People row shows *Can open*, *Role* and *Because* — direct invite, team, or whole organisation (`03`). "If a client can still open a project after you remove them from a team, look for a second way in."
- **Teams are places, not lists**: "Open *Where it is* before adding anyone. Every new member inherits the places listed there" (`03`).
- **Links between workspaces are one-way**: a teacher sees both students' work, students cannot see each other (`27`).
- **Secrets never enter the folder**: "Keep the key out of chat, HTML and the ZIP" (`04`, `16`).
- **Concurrency is by convention**: "put your name on the pen before you edit. If 2 people save the same file at once, the last save wins and nobody is told" (`15`). This is the one place the posts admit an open seam.

### What people actually build with it

- **Operations room** — trade contracts: quotes in, checked, priced, drafted, signed; "the AI never decides the money and never sends anything" (`15`).
- **Visual identity room** — one "look plate", every new picture measured against it, drift remade from the plate rather than patched (`16`).
- **Weekly reporting room** — six warranty reports in, one board out, "a script does every count" (`17`).
- **Teaching** — a cohort course, one workspace per learner plus a linked teacher workspace (`12`).
- **Consulting** — a done-for-you "AI office" with a monthly fee (`13`); a website rebuild sold with a set number of revision rounds (`14`).

## 3. How it integrates with ICM

ICM's claim is that folder structure is the agent architecture: numbered folders carry sequence, hierarchy carries context scoping, plain markdown carries state, and one agent reading the right files replaces a multi-agent framework. EdubaWare takes each of those and gives it a UI, a seat count and a version number. Point by point:

- **The folder is still the program.** Nothing in the product asks you to write a prompt instead of a folder. The ZIP *is* the agent; `START.md` is the entry file that routes and stores nothing else (`05`: "Open `START.md` → Open the deliverables").
- **Numbering encodes order.** The games ship `00_START_HERE/` and `10_Play/` (`28`, `29`); rooms run "7 stages: quotes in, check quotes, compare and pick, contract terms, scope of work, ready to send, edit and sign" (`15`).
- **Factory vs. product is a first-class product concept.** Studio templates and versions are the factory; workbenches are the product; promoting a version changes what a *new* run starts from and leaves old runs alone (`02`). The price list and script in the quote writer are L3 reference material; the job file is L4 (`11`).
- **Every step ends at a check, and a fail stops the run.** "Each stage ends with a person reading what the AI made. A checker confirms the price, the GST and every open item, and a check that says fail stops the work" (`15`). In the picture room the check is a script plus a person typing `pass` and their name, and "if the light check failed, the room refuses the pass, even when someone types 'that looks great! pass'" (`16`). That is `check.md` enforced by the runtime instead of by discipline.
- **Scripts compute, the model drafts.** The quote total is recomputed by a script, not the model (`11`, `15`); the same job asked two ways gives 12 gallons from the model and 13 from the folder, because the model dropped the waste allowance (`25`). The lesson is ICM's, demonstrated rather than asserted.
- **Load only what the step needs.** Robo-Intern makes the token budget physical: "give him too much and his brain jar fogs" (`28`). The product can also *break* this invariant — *Shared workbenches* lets the agent read across workbenches, which is exactly the context bleed ICM forbids, so it ships off by default (`02`, `05`).
- **One folder, one job.** Every use case is a room with one job, and Robo-Intern's 13 levels walk the same vocabulary: "folders, signposts, a map, stages, handoffs, old copies, sign-offs" (`28`).
- **Instantiate by copying.** "New workspace from this", one per persona, template versions (`02`, `05`). No blank pages anywhere in the product.
- **The walk test is a feature.** ICM's acceptance test — an agent with no memory answers *where am I* and *what do I do* from the folders alone — appears twice: Bip the intern has no memory of you (`28`), and ICM Teacher's *Stranger test* runs "a new EdubaWare chat, with no memory of you, tries the job with your folders and shows what it read and where it got stuck" (`29`).
- **One agent, many humans — but the same principle.** The contract room opens by naming the anti-pattern ICM was built against: "Giving everyone their own AI chat doesn't fix it. That's just more silos" (`15`). EdubaWare replaces N private chats with one folder and N readers of it.

### ICM vocabulary → EdubaWare surface

| ICM | EdubaWare |
|---|---|
| Entry file (`AGENTS.md`) | `START.md` in the template; in Robo-Intern, "the map you place at the door is a CLAUDE file" |
| Stage `CONTEXT.md` | each stage inside the folder; the room's stages in the chat |
| Factory (L3) | Studio template + version; org secret; MCP server tool list |
| Product (L4) | workbench files; run artifacts |
| Check | stage check read by a person; script check + `pass` with a name |
| Load only what the step needs | per-workbench folders; *Shared workbenches* off |
| Instantiate by copying | *New workspace from this*, one workbench per persona |
| Walk test | Stranger test; Robo-Intern levels |

## 4. What EdubaWare adds to the method (analysis)

1. **Distribution.** ICM describes a workspace; EdubaWare makes it deployable — seats, roles, invites, versions, an org landing page. That is what turns the method into something you can sell (`12`–`14`) rather than something you run alone.
2. **Governance in the structure, not beside it.** Org-level secrets and per-workspace MCP grants put the "what may this step touch" boundary in the platform instead of in a paragraph of the contract (`04`).
3. **Checks with teeth.** A script that can refuse a human's `pass` is stronger than a convention; that is the most consequential thing the product does to ICM.
4. **The failure modes become teachable.** Both games are ICM pedagogy by simulation: context overflow, misplaced facts, missing handoffs, a client who keeps calling back (`28`, `29`).

And two places where the fit is not yet tight:

- **Concurrency is unsolved.** "Last save wins and nobody is told" (`15`) is the opposite of a check. A multi-writer folder needs a conflict rule as explicit as the pen rule, or work silently disappears.
- **Version drift.** Existing workbenches keep their old version (`02`) — correct for reproducibility, but it means a fixed template does not reach work already in flight, which is the drift ICM warns about at the schema level.

## 5. One-line summary

EdubaWare is ICM with a front door: the folder stays the program, the checks stay the stops, and the only thing the product really changes is who is allowed to read the same files at the same time — which is the question ICM never had to answer while one person held the pen.
