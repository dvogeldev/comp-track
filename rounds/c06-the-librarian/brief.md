# C06 — THE LIBRARIAN

**The job:** a specialist that answers only from a reference layer it keeps, and learns from its corrections.

**You will learn to**
- **ICM:** keep one canonical source, load only the reference a question needs, and log corrections.
- **EdubaWare:** open a new chat on the same workbench and find the corrections still there.

**Learn first:** [Lesson 1: EdubaWare Game: Robo-Intern](https://www.skool.com/cliefnotes/classroom/707392a6?md=0ab68dcef7b8493eab71ce8cee717fbb) · [Quick Lesson 05: Workspace, workbench, chat](https://www.skool.com/cliefnotes/classroom/707392a6?md=85d9381ccddc4718979ae5a6c68a5234)

**The idea.** Give an AI too little and it guesses. Give it everything and it mixes things up, which is what happens to Bip's brain jar in Robo-Intern. So the Librarian needs an index that points each kind of question to the right file. Its memory belongs in a file as well, because a chat's memory ends with the chat.

**The challenge**
1. Put the material itself in `reference/`: your procedures, prices, standards and past jobs. Do not summarise it.
2. Write an index that says which file answers which kind of question.
3. Have each answer name its source and list the files it loaded.
4. When memory and the reference disagree, the reference wins.
5. When the reference has no answer, say so.
6. Carry over your C05 corrections log. It needs at least three real, dated corrections, and each must change a later answer.
7. Write a check that finds duplicate role files anywhere in your repo.

**Your practice**
- **Imports:** `kit/musts/`, `kit/compute/`.
- **Adds:** `kit/sources/` (source tags, the duplicate check and the corrections log).
- **Used again in:** C07, C08, C09, C11, C17, C22, C24.

**Check yourself**
- Correct it, open a new chat on the same workbench, and ask again. Is the correction used?
- For three answers, was every loaded file needed?
- Ask something your reference does not cover. Does it say so?

**How it's judged:** judges ask fifteen questions, five with no answer in the reference. They then correct the Librarian twice and check that both corrections reach the log and change the next answer.

**What carries the weight:** answers come only from the source (40); one source, loaded sparingly (25); corrections last (20); evidence and honesty (15). Out of 100.

**Disqualifier:** two copies of a role file, a check copied out of `kit/`, or an empty or placeholder corrections log.

**Submit:** eight answers of your own, two of them with no answer in the reference, with sources and files loaded, the log, and the duplicate check's output.

**Stretch:** ask the same five questions with the index and then with every file loaded. Compare the answers.
