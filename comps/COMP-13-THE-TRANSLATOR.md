---
title: "📦 COMP #13: THE TRANSLATOR"
description: "Judging write-up, read of every repo, field lessons"
comp: 13
lesson_id: d1fa5b98df0341aab63cb8dc0900fd87
url: https://www.skool.com/cliefnotes/classroom/7634b927?md=d1fa5b98df0341aab63cb8dc0900fd87
published: true
---

Every entrant gets a file, built from a real read of your repo at the commit that was public when the clock stopped. Premium and VIP, same as the comp. (FEEDBACK FILE AT BOTTOM OF PAGE)

## 🔍 HOW THE JUDGING WAS ACTUALLY DONE

We cloned every repo and pinned it to its last commit before the deadline. One repo had commits after the clock, and we read the deadline version.

Then we followed the rubric in order, for all eighteen. Schema in reference/ first. Then identity, rules, examples, README, looking for one rule in particular: what to do with a field the input never mentions.

Then we ran your folder three times. Once on the input you shipped. Once on that input with something the schema needs cut out: the total, the date, the last third of the call. Once with irrelevant material stapled on: a tangent, a forwarded email, a reply-all. We put the three outputs side by side and checked fields, order, and whether the empties were marked or dropped.

Then the trace table. Five claims from your own committed output: a number or date, a name, an action, the field that needed interpretation, and the one that looked too clean. For each, we found the line it came from. Then two reverse checks: things the input states that the schema should have caught.

Sixteen of you ship a checker. We ran every one and planted one fault in each. Two of you ship no code, so we built the checks your rules describe and ran those.

The comments got you through the door. The judging happened in the trace tables.

## 📊 WHAT THE FIELD SHOWED

Three lines split this field.

The first is the degraded test, and almost nobody broke on it. The rubric expected most entries to hand back a shorter document when the input ran short, the mark of a summarizer. Seventeen of eighteen kept the full shape and wrote not in source where the gap was. The brief named the hard case precisely, and the field built for it.

The second is the gap between the quote and the value. Fourteen of sixteen checkers caught the fault we planted, by name. The two that missed had the same blind spot, and so did every trace-table problem we found. The gate proves the quoted words exist in the input. It does not prove the value next to them says the same thing, or that the quote answers the field it sits in. A name changed in the value while the quote stayed clean. An owner borrowed from the wrong line. A sentence on a slide that paraphrased the source instead of quoting it. The quote checker is now standard. The value checker is the next one.

The third is noise, and it split the field almost in half. Seven builds wrote a contract that says every line of the input must land somewhere. That is a strong rule against silent omission, and it means a stapled email has nowhere to go but into the output. It became a compliance row, a meeting speaker, an allergen on a meatloaf. Every leaked line was quoted and cited, so nothing was invented. It was still on the page. The builds that handled it best had a fixed place for material that is not the source, and said so.

## ✅ WHAT HELD UP

🔹 Jeff Van Leenen's the-translator, the winner. A category is filled only from a line that literally prints a category. We cited the store name as a category and the gate refused it, because that line is the wrong kind of line.

🔹 Jesse Sullivan's blog-copy-translator. Every meta field copied or marked, alt text included, and a rule that says never promote the first line to the title.

🔹 Sergey Manevitch's Idem. Our run on his real changelog matched his committed output byte for byte.

🔹 Junmarvi Tampac's epc-request-translator. Eleven fields in fixed order, refused in code if a single key moves.

🔹 Matthew Mazur's RFP-COMPASS. An instruction planted inside the input, quoted and never obeyed.

🔹 Derrick Kremer's allergen-translator. Two citations per cell: the recipe line and the lookup-table row.

🔹 Till Trojer's intention-or-control. A policy register that never grades a rule. The word "weak" fails the shape gate.

🔹 Raph Mercado's solicitation-translator. Twenty runs committed with their results, the failures included.

🔹 Nika Marsagischvili's cv-game-translator. A creative output that invents nothing, with a rule against the one thing a game CV would want to make up.

🔹 Mike Burford's qa-intake-translator. An input built to stop the run, shipped next to two that do not.

🔹 Sean Vargas's icm-translator. A verifier that never imports the converter, so the thing that writes the output is not the thing that blesses it.

🔹 Gabriel Azoulay's essay-carousel-translator. A slide count enforced in code, so a short carousel cannot pass.

The full roster is in the package. Every entrant, every build, and the idea each one owns.

## ⚠️ WHAT WAS MISSED

🔸 The value next to the quote. Most checkers in this field confirm that a quoted string exists in the input. Fewer confirm that the field's value matches the quote, and fewer still that the quote belongs in that field. Jeff Van Leenen's gate checks the kind of line a value came from. Jesse Sullivan's Fields gate caught a real line placed in the wrong field. One check per field that compares the value to its cited line is the whole fix.

🔸 The interpretive field without a rule. The rubric allows a judgment field only when rules.md says how to derive it from the input. Where that rule was missing or loose, the output filled the gap with something reasonable: a year, a worker, a link between two real lines. Reasonable is not the same as in the source. Derrick Kremer ships the lookup table and the rule. Darren Soares leaves deal stage and priority for the person who owns the deal.

🔸 Noise with nowhere to go. A contract that says every line must land somewhere needs a place for lines that are not the source. Jeff Van Leenen, Michael Amad and Sergey Manevitch each have a fixed unmapped section, and the noise went there instead of into the fields.

## 📄 THE FILES

📄 README.md, the roster. Every entrant, every build, and the idea each build owns. Read it before your own file.

📄 your-name.md, one per entrant. What you built in a line, a read of each of the four dimensions, your trace table with the five claims we picked and where we found them, two things that worked with the file path behind them, two fixes you can act on this week, and the one thing that would have moved you up. No scores.

## 🧭 HOW TO USE YOURS

Read the trace table first. It is the most useful thing in the file. Five claims, five locations. If a row says stretch or not in source, that is the exact place to look.

Then read two other files. The overlaps are the point, and this cycle they are specific: three builds landed on the same answer to noise, a fixed place for anything that is not the source.

If the fixes in your file cost an afternoon, spend the afternoon. Updated builds get re-read.
