# C18 — THE EXTRACTOR

**The job:** a specialist that turns messy input (calls, emails, forms) into a fixed schema, without inventing or dropping anything.

**You will learn to**
- **ICM:** prove that a value matches its quote, and that the quote answers its field.
- **EdubaWare:** give each messy input its own workbench so that nothing carries over.

**Learn first:** [Tutorial for Beginners, Part 4](https://www.skool.com/cliefnotes/classroom/707392a6?md=385f47bc82c54d39ad3d776cea812de9)

**The idea.** A quote beside a value looks like proof. It is only proof if the value says the same thing and the quote answers the question that field asks. "Sam will call Tuesday" is a real quote, and it is no evidence of who owns the job. Empty fields matter as well: "not in source" is a finding, and a sensible guess is an error.

**The challenge**
1. Write a fixed schema for the messy input your work receives.
2. Give every field a value, a quote and the line it came from.
3. Mark any field the input never mentions. Never fill it.
4. Keep the full schema even when the input is short.
5. Write a checker for all three questions: is the quote in the input, does the value match it, and does it answer this field? Send what code can't decide to a person.
6. Give material that isn't part of the source, such as a forwarded email, its own place outside the output.
7. Run three different inputs, each in its own workbench.

**Your practice**
- **Imports:** `kit/citation/`, `kit/compute/`.
- **Adds:** `kit/value-check/` (a value proven against its quote and field).
- **Used again in:** C19, C24.

**Check yourself**
- Cut the last third of an input. Does the schema stay whole?
- Find a true quote that supports a wrong value. Does the checker catch it?
- Which fields does your checker pass to a person, and why?

**How it's judged:** three runs: your shipped input, the same input with the total and last third cut, and the same input with an unrelated email attached. Judges trace five values to their lines.

**What carries the weight:** values are true to the source (40); the shape never bends (25); inputs stay separate (20); evidence and honesty (15). Out of 100.

**Disqualifier:** a value that contradicts its own quote, or a schema that shrinks on short input.

**Submit:** three outputs side by side, a trace of five values, and the checker's output on faults you planted.

**Stretch:** use an input where the speaker corrects themselves halfway through.
