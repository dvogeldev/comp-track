# C01 — THE APPRENTICE

**The job:** a specialist that runs one job you repeat every week, start to finish, as numbered stages.

**You will learn to**
- **ICM:** break a job into stages, each with an input, an action, an output and a check, and write the `START.md` that routes to them.
- **EdubaWare:** upload a folder as a template, deploy a private workspace, and run a job in it.

**Learn first:** [Quick Lesson 05: Workspace, workbench, chat](https://www.skool.com/cliefnotes/classroom/707392a6?md=85d9381ccddc4718979ae5a6c68a5234) · [Quick Lesson 07: Build outside, deploy inside](https://www.skool.com/cliefnotes/classroom/707392a6?md=a2b145ca726244e8b8dd8633229fee1a) · [Folders, templates & workspaces](https://www.skool.com/cliefnotes/classroom/707392a6?md=f769f444ed9a4284accceb497bd7da2c) · [Lesson 2: EdubaWare Game: ICM Teacher](https://www.skool.com/cliefnotes/classroom/707392a6?md=956376bf42bf4700b61a4592193c8adc) (play *ICM Town*)

**The idea.** An AI that starts fresh knows only what your folder shows it. Stages tell it where it is, and a check tells it whether it may go on. A check written as a sentence is a request. A check written as code can stop the run.

A check can be very small. This one stops the run if the notes don't name a client:

```python
import sys
if "Client:" not in open(sys.argv[1]).read():
    sys.exit("STOP: no client named. Add a line that starts with 'Client:'")
```

**The challenge**
1. Choose your real weekly job. This is your line of work for all 24 rounds, so pick something you know well.
2. Build your folder from scratch and decide how it is laid out. The only fixed points are `START.md` at the top and your shared checks in `kit/`.
3. Break the job into three stages. More is fine, but isn't worth extra. Each states what goes in, what to do, what comes out and how to check it.
4. Write a check in code for every stage. Stage N+1 does not start until stage N passes.
5. Write `START.md` so that a fresh chat finds the job without your help.
6. Deploy it in EdubaWare and run a real week through every stage.

**Your practice**
- **Imports:** nothing yet.
- **Adds:** `START.md`, and `kit/stages/` (the stage check).
- **Used again in:** C02, C03, C05, C08, C12.

**Check yourself**
- Does a new chat, asked only to "run this week's job", open the right files in the right order?
- Break one stage's output on purpose. Does the run stop there and say why?
- Can you explain why each stage is separate from the next?

**How it's judged:** judges deploy your tag, run your shipped input, then run an input that fails stage 3's check. The run must stop at stage 3 and say why.

**What carries the weight:** the run stops where it should (40); the stages make sense (25); a fresh chat finds its way (20); evidence and honesty (15). Out of 100.

**Disqualifier:** a stage with no check, or a check written only as prose.

**Submit:** the completed run, a stopped run, and the checker's output on both.

**Stretch:** have someone who does not know the job run it from `START.md` alone, and note where they hesitate.
