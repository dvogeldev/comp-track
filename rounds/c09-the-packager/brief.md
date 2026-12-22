# C09 — THE PACKAGER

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
