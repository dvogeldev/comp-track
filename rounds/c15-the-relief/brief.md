# C15 — THE RELIEF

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
