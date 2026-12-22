# C11 — THE RECORDER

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
