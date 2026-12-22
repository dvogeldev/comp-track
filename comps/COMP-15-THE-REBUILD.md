---
title: "📦 COMP #15: THE REBUILD"
description: "Judging write-up, named builds, feedback format"
comp: 15
lesson_id: 2b3ccc0b73c243b7b6137993f6b60da3
url: https://www.skool.com/cliefnotes/classroom/7634b927?md=2b3ccc0b73c243b7b6137993f6b60da3
published: true
---

Every entrant gets a file, built from a real read of your repo at the commit that was public when the clock stopped. Premium and VIP, same as the comp.

(FEEDBACK FILE AT BOTTOM OF PAGE)

**🔍 HOW THE JUDGING WAS ACTUALLY DONE**

We cloned every repo and pinned it to its last commit before the deadline. Nobody had a commit after the clock.

Then we followed the rubric in order, for all seven. The pin first: original/ against the judged commit, byte for byte. Six folders matched. One entry had no folder and pointed at an earlier commit in its own history instead, which cannot move. Then the feedback file, read before anything else, the three lines written down, and the file diffed against the one we sent. Then git log on original/, and git log on questions.md against rebuild/. Then every question mapped to the line it serves.

Then both arms. Where your harness would run on our machine, we ran it as shipped on both arms and compared every result with results.md. Where it would not, we ran both arms on the same model with the same prompt and each arm's own files. Then one question of our own, aimed at one of your three lines, with the expected answer written before running, on both arms.

results.md last. It was the one file we read after we had our own numbers.

**📊 WHAT THE FIELD SHOWED**

Three lines split this field.

The first is the planted question. Four rebuilds won theirs outright on an input the author never saw: term for term on a scored lead, fail-closed on two citation swaps, a frozen return twice over, eight of eight noise lines held in one section. Two tied on the author's own bar. One won on the sentence and lost on the page its own reference gave. It separated the field more cleanly than the entrants' own questions did, because it is the only question in the repo whose answer the author could not have predicted.

The second is the order. Six of seven committed questions.md before rebuild/, and git says so. Three of those say in their own results.md that the rebuild was built first, or the questions shaped on a prototype of it. All three said it plainly. The step is about when the questions were written, and git can only show when they were committed. The entries that sealed questions by hash before any run, for the parts of their evidence where they did, proved the order. The rest asserted it.

The third is the cost of the fix. Every rebuild changed something, and most results files say "no regressions." We found one in almost every entry: a validator that needs a newer Python than the original, a stop shape the session writes around, a format line that went missing with a deleted file, a real deadline that changed sections when a new rule landed. None of them undoes the fix. All of them belong in results.md, and the entries that reported their own were the ones whose numbers we trusted most.

**✅ WHAT HELD UP**

🔹 Gabriel Azoulay's can-spam-auditor-rebuild, the winner. The quote check searches only under the section the citation names, keyed off the rule map he already had. A citation moved one subparagraph over fails by name. A held-out question set with a defect both arms miss, left unfixed on purpose.

🔹 Mike Burford's qa-intake-translator-rebuild, second place. A record count that fails a dropped record by name, including the one our Comp #13 read missed. The only examples.md in the field that shows a fix firing.

🔹 Matt H's realee-lead-desk-rebuild. Four lines changed in rules.md, four files deleted because his own grid said they earned nothing, and a lead he had never seen scored on the changed rule exactly as predicted.

🔹 Jeff Van Leenen's diagnostician-rebuild. A refusal that is one fixed line and a copied cause, with the gate reading the line out of rules.md. Ten blind requests sealed by hash before a session ran.

🔹 Matthew Mazur's RFP-COMPASS. The Comp #13 judges' own noisy packet, all eight stapled lines held in Section 12, validator passing. The PDF trace still accounts for every bullet.

🔹 Pascal Pollack's ste100-comp15. Twenty-seven quoted sentences from the standard, every one verbatim, and a folder that quotes the rule word for word on a question he had never seen, where the original refused.

🔹 Andrés Curcio's icm-map-my-folder. A recorder that refuses to write a record in which no model ran, and a scorer that regenerates every verdict offline. Three outsider questions failing, kept with the cause.

**⚠️ WHAT WAS MISSED**

🔸 Both arms. The brief's deliverable is old against new. One entry never walked the old map at all. One measured three of its five arms on a system prompt that never reached the model. Run the original first, with the same command, commit it before you touch rebuild/, and check that what you sent is what arrived.

🔸 The fix in examples.md. The rubric asks for one example that shows a fix in action. Four of seven left the file byte-identical. One deleted it. One shows it. The file that teaches the model what the fix looks like was the one nobody opened.

🔸 The diff command. Nobody put one in the root README. The deliverable is the delta between two folders, and every README left a stranger to work out how to see it. One line: git diff --no-index original rebuild.

🔸 The cost. "No regressions" appeared in results files where we found some. State what the fix broke, even when it is small. A results file with something in that section is the one we trust.

**📄 THE FILES**

📄 README.md, the roster. Every entrant, what they rebuilt, and the idea each rebuild owns. Read it before your own file.

📄 your-name.md, one per entrant. What you rebuilt in a line. The three lines from your feedback and whether each one closed, with what we ran. A read of each of the four dimensions. Our planted question and what both arms did with it. Two things that worked with the file path behind them, two fixes you can act on this week, and the one thing that would have moved you up a tier. No scores.

**#🧭 HOW TO USE YOURS**

Read the closure table first. Three lines, three verdicts. If a row says partly, that is the exact place to look, and the evidence column says what we ran.

Then read the planted question. It is the one test in your repo you did not write, and what each arm did with it is the clearest measure of the rebuild you have.

Then read two other files. The overlaps are the point, and this cycle they are specific: the entries that won their planted question had moved the fix into the file the model reads, and the entries that tied had the fix right and the behavior around it loose.
