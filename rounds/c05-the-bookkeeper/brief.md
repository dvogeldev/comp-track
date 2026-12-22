# C05 — THE BOOKKEEPER

**The job:** a specialist that turns a weekly pile of reports into one board of counts, totals and ages.

**You will learn to**
- **ICM:** split the work, so the model labels and a script counts.
- **EdubaWare:** run a script in your workspace, with a fresh workbench for each run.

**Learn first:** [Use Case 03: The warranty room](https://www.skool.com/cliefnotes/classroom/707392a6?md=e0f6f3a3277a4b9b897e1d4b0dd644c5) · [Experiment: 2 AI desks do 1 job](https://www.skool.com/cliefnotes/classroom/707392a6?md=143b9e53761b421bb555dd0afb697fb9) · [Tutorial for Beginners, Part 4](https://www.skool.com/cliefnotes/classroom/707392a6?md=385f47bc82c54d39ad3d776cea812de9)

**The idea.** In the two-desks experiment, the AI worked out 12 gallons and the folder's script worked out 13, because the AI forgot the waste allowance. Deciding what a line *is* takes judgment, so the model does it. Deciding how many there are does not, so code does it. Then anyone can follow a total back to where it came from.

**The challenge**
1. Gather at least six real or realistic reports of the kind your C02 Gatekeeper lets in.
2. Have the model label each line and save the labels to a file.
3. Have a script do every count, sum and date calculation from that file.
4. Build the board once per batch, showing the chain from source line to total.
5. Run the same batch three times in fresh workbenches and compare the results.
6. Start a corrections log. Whenever you correct the AI, record the date, what was wrong and what is right. C06 needs it.

**Your practice**
- **Imports:** `kit/stages/`, `kit/musts/`.
- **Adds:** `kit/compute/` (counts, sums and dates, with the chain), and your corrections log.
- **Used again in:** C06, C07, C08, C10, C18, C20, C23.

**Check yourself**
- Pick any total. Can you reach its source lines in under a minute?
- Add three totals by hand. Do they match?
- If two runs differ, was it a label or a sum that changed?

**How it's judged:** judges run the same batch five times and recompute every total by hand.

**What carries the weight:** the numbers are right (40); you can follow the chain (25); the script does the counting in the room (20); evidence and honesty (15). Out of 100.

**Disqualifier:** any count, sum or date difference produced by the model, or a worked example whose numbers break its own rules.

**Submit:** three runs of one batch, your hand check, and the chain for three totals.

**Stretch:** ask the AI for the totals without the folder. Explain each difference you find.
