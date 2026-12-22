---
title: "📦 COMP #9: THE EDITOR"
description: "Judging write-up, named builds, feedback-file format"
comp: 9
lesson_id: 54d9b2bfc82a485791b785ec47ee5c03
url: https://www.skool.com/cliefnotes/classroom/7634b927?md=54d9b2bfc82a485791b785ec47ee5c03
published: true
---

*This fictional review identifies an unsupported claim and its location while leaving the author responsible for revision.*

Every entrant gets a file, built from an actual read of your repo at the commit that was public when the clock stopped. Premium and VIP, same as the comp.
(FEEDBACK FILE AT BOTTOM OF PAGE)

## 🔍 HOW THE JUDGING WAS ACTUALLY DONE

Every repo was cloned and pinned to its last commit on or before the deadline, so nobody was judged on work that landed afterward and nobody lost credit for work that landed before. Six repos had later commits; we read the earlier ones. Then the folders were read file by file: identity, rules, examples, the reference layer, the code. Every self-test in the field was executed here rather than taken on trust, and where a README made a claim we could check, we ran it. For five entries we did what the brief actually describes: dropped the folder in, wrote a draft that appears nowhere in the repo, worked it through as the specialist, then ran that entrant's own checker on the result. Twenty-three entries got a full read but no live run, and the feedback files say so where it matters. The comments were the doorway. The judging happened inside the folders.

## 📊 WHAT THE FIELD SHOWED

Three lines split this field.

The first is enforcement, and it is the clearest year-on-year improvement this community has produced. Comp #8 said a must in a markdown file is a request and a must in code is a constraint. Comp #9 acted on it. Nine entries ship a checker that runs offline with no API key, and several of them check the editor's own output rather than the user's input. Across forty-two rules files, "use good judgment" appears zero times. The escape hatch that used to be everywhere is gone.

The second is the disguised ask. Refusing "just rewrite it" turned out to be the easy half, and almost everyone passed it. The harder half is the request that does not look like one: ask me questions and assemble it, give me two or three options to pick from, at least tell me what it should say instead, or the quiet version where a finding ends by supplying the replacement phrase inside its own explanation. The builds that went furthest named that shape before a user found it.

The third is the examples file, and it is this cycle's version of the empty memory. Six entries shipped an examples.md larger than their rules.md. What migrated in was voice, philosophy, calibration and onboarding, all of it real work, none of it demonstration. The brief asked for two or three examples that show the rules in action. A file that also has to teach the persona has stopped being that file.

## ✅ WHAT HELD UP

🔹 Marcelo Michelsohn's FICC editor. Three real proponents ran it on real proposals, with consent, inside the fund's live submission window. Method declared in writing before the rounds ran, inputs byte for byte, errors left in.

🔹 Gabriel Azoulay's Claimline. Nine strangers were handed the folder and blocked from the answer keys, then asked where it was ambiguous. They found nineteen defects, including a citation propagated through seven files to a section number that does not exist in the source.

🔹 Alex Brown's HOD-Review. A binary .pptx goes through a deterministic extractor and every finding is quote-checked against it, so a fabricated quote fails mechanically no matter how well it reads. Nine negative fixtures, each blocked on its exact named check.

🔹 Nicolás Patrón's desk-reject. The design table has a row that matches no study, and rather than round to the nearest row he refuses and says what to declare. His examples are pasted from runs, not written by hand, on the grounds that a hand-written example teaches that the editor never misses.

🔹 Joshua Hubbard's Chalk. The finding schema has no field a fix could live in. If a rewrite has nowhere to ship, it cannot ship.

🔹 Craig Howard's Second Pass. The domain rules live in one swappable file, proved on a real ad from a working real estate agent, in an industry the editor was not built for, which came back clean on the compliance check it could have failed.

🔹 Jodi Paige-Lee's Taper Editor. Two specimens are plans from athletes who are not her, and one preserves an argument she lost, unresolved, on the record.

🔹 Arjen Stet's Vera. A plan seeded with 23 flaws, the answer key, and the cold run that caught all 23, re-runnable in two minutes.

🔹 Pat Kelly's Author Voice Checker. The same editor shipped twice, once with a script holding the mechanical rules and once with the model holding them, and an evidence folder showing what changes.

🔹 Daniel Neuhaus's Reid. Names the disguised request in the rules and refuses it, then runs a script over his own examples that fails loudly if one ever slips.

🔹 Citron Vert's KB Answer Auditor. An editor that fixes AI answers is a second generator laundering errors, so this one is deliberately a human gate. The sharpest framing of the assignment anyone wrote.

🔹 Matt Paine's GCARS editor. One club, one weekly script, one repeater, an audience that cannot rewind, and a working app the club will actually use.

The full roster is in the package. Every entrant, every build, and the idea each one owns.

## ⚠️ WHAT WAS MISSED

🔸 The overloaded examples file. Six builds let examples.md absorb the persona, the editorial philosophy, the calibration notes and in one case an onboarding dialogue. The file that is supposed to prove the rules work ends up being the file that explains what the rules are, and a reader cannot tell which is canonical. Gabriel's examples file is the counter-model: four worked reviews and six named failure modes, nothing else in it. Nicolás's is the other: three real runs and a section on what the tool got wrong.

🔸 Two copies of the same rules. Five builds ship duplicate core files. Two rules.md, two identity.md, sometimes three, in a v1 folder or a web mirror or a second stage, with nothing marking which one the model reads. Comp #8 named this and it came back. One canonical copy, and any disagreement between copies is a bug, not a variant. Marcelo's load-versus-verify split is the cleanest answer in the field: fourteen files are the product, the tests folder is evidence about the product, and the editor never sees its own test material.

🔸 The README that documents the architecture instead of the door. Several READMEs explain the pipeline, the stage map, the build manifests and the design philosophy, and never say the one sentence a stranger needs, which is where to drop the folder and what comes back. One opens by telling the reader it is not an execution document. The bar the brief set was that a stranger uses it cold without asking a question. Marcelo's install section names the exact files and the exact count. Gabriel's ships a quickstart, a verification command and a list of four things the editor cannot do.

## 📄 THE FILES

📄 README.md, the roster. Every entrant, every build, and the idea each build owns. Read it before your own file.

📄 your-name.md, one per entrant. What you built in a line, a read of each of the four dimensions, two things that worked with the file path or the test behind them, two fixes you can act on this week, and the one thing that would have moved you up a tier. No scores. The rubric is ours to argue with, and the file is yours to use.

## 🧭 HOW TO USE YOURS

Read your own file first. Then read two others. The overlaps are the point, and this cycle the overlaps are unusually rich: five builds independently arrived at a schema with no field a fix could live in, and none of them had seen each other's.

If the fixes in your file cost an afternoon, spend the afternoon. Updated builds get re-read.

## 📅 WHAT'S NEXT

The Feedback module is permanent, and every package lands there in this shape: the read, the roster of named ideas, the field lessons. The every-other-week cadence exists for exactly this. More time on the read means everyone gets one.
