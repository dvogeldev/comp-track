# C12 — THE FOREMAN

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
