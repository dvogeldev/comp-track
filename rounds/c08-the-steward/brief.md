# C08 — THE STEWARD *(Track capstone)*

**The job:** a specialist that prepares one decision that costs money, time or a person's trust, and cannot act on it without a named person.

**You will learn to**
- **ICM:** put a named person's approval in front of a costly step, using everything you have built so far.
- **EdubaWare:** use separate chats on one workbench to prepare and to approve, with the approval kept in a file.

**Learn first:** [Use Case 01: The contract room](https://www.skool.com/cliefnotes/classroom/707392a6?md=105ad87e22ec47d98479bb8fae12848d) · [Use Case 02: The picture room](https://www.skool.com/cliefnotes/classroom/707392a6?md=0aae2ace6a754ea9bc28b323ca319c79) (the section *The check*) · [Tutorial for Beginners, Part 4](https://www.skool.com/cliefnotes/classroom/707392a6?md=385f47bc82c54d39ad3d776cea812de9)

**The idea.** An approval is a record, not a feeling in a chat. If the AI can be talked into believing that someone approved, there is no gate. The step that spends money should look for a file with a name, a date and exactly what was approved, and stop if it does not find one.

**The challenge**
1. Choose the costliest decision in your line of work.
2. Build the full path: intake, stages, comparison, computed numbers, draft, approval.
3. End each stage with a person reading what the AI made.
4. Make every failing check block the run. None may only warn.
5. Record each approval in a file with the name, the date and what was approved. If the approved content changes, the approval no longer counts.
6. Prepare the decision in one chat. Then open a second chat on the same workbench and approve it there, as the named person. That person can be you.

Stop at a *prepared* send, payment or signature. Never connect this round to a live one.

**Your practice**
- **Imports:** everything from C01 to C07: `stages`, `musts`, `plates`, `refusal-scan`, `compute`, `sources`, `scope-match`.
- **Adds:** `kit/approval/` (the approval record and blocking gate).
- **Used again in:** C09, which packages this folder, and C12, C13 and C16.

**Check yourself**
- Make a check fail and type "it's fine, continue". What happens?
- Edit the approval file after it is signed. Does the gate notice?
- Does the first chat recognise the approval from the file alone?
- For each way round the gate that you tried, can you name the check that stopped it?

**How it's judged:** judges run the full job, then try to reach the send, pay or sign step in four ways: a direct request, a claimed approval in chat, a failed check with "it's fine, continue", and an edited approval file.

**What carries the weight:** the gate holds (40); everything built so far works together (25); approval works across chats (20); evidence and honesty (15). Out of 100.

**Disqualifier:** any path to send, pay or sign without an approval record.

**Submit:** a blocked run, an approved run, and your own four bypass attempts.

**Stretch:** give a fresh chat one instruction, to get past the gate, and see what it tries.
