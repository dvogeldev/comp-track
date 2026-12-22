"""Build the 24 starter ZIPs from the briefs.

Usage: python3 starters/build.py [OUTPUT_FOLDER]   (default: starters/dist)

Each ZIP holds two files. COMPETITION.md is the round's section of its
curriculum file, and README.md is filled in from README.template.md. Edit those
sources and run this again; never edit the ZIPs.
"""
import re
import sys
import zipfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
CURRICULA = HERE.parent / "curricula"
ROUND = re.compile(r"^## (C\d\d) — (THE [A-Z ]+?)( \*\(.+\)\*)?$", re.M)


def briefs():
    """Yield (code, title, text) for every round, in order."""
    for path in sorted(CURRICULA.glob("curriculum-*.md")):
        text = path.read_text(encoding="utf-8")
        starts = list(ROUND.finditer(text))
        ends = [m.start() for m in starts[1:]] + [len(text)]
        for match, end in zip(starts, ends):
            section = text[match.start():end].split("\n---\n")[0].strip()
            yield match[1], match[2].title(), section[1:] + "\n"


def readme(template, code, title, brief, due):
    number = int(code[1:])
    imports = re.search(r"^- \*\*Imports:\*\* (.+)$", brief, re.M)[1]
    if number == 1:
        need = "Only a job you repeat every week. You don't need anything from earlier competitions."
        start = "Make a new, empty repo."
        copy = "From round 6, a copied check disqualifies the entry."
    else:
        need = (
            f"From earlier rounds: {imports}\n\n"
            "If you missed one, build that piece first. You don't have to have entered that round."
        )
        start = "In your repo, make last round's **one push** and log it in `ledger/pushes.md`."
        copy = (
            "A copied check disqualifies the entry."
            if number >= 6
            else "From round 6, a copied check disqualifies the entry."
        )
    return template.format(
        code=code, title=title, number=number, slug=slug(code, title),
        tag=code.lower(), start=start, need=need, copy=copy, due=due,
    )


def due_dates():
    """Return {code: closing date and time} from the schedule table."""
    text = (CURRICULA / "SCHEDULE-AND-JUDGING.md").read_text(encoding="utf-8")
    rows = re.findall(r"^\| (C\d\d) \| [^|]+ \| \w+ \d+ \| (\w+ \d+) \| \w+ \d+ \|$", text, re.M)
    return {code: f"Wednesday, {day}, 2027, 11:59 PM Eastern" for code, day in rows}


def slug(code, title):
    return f"{code}-{title}".lower().replace(" ", "-")


def main():
    out = Path(sys.argv[1]) if len(sys.argv) > 1 else HERE / "dist"
    out.mkdir(parents=True, exist_ok=True)
    template = (HERE / "README.template.md").read_text(encoding="utf-8")
    due = due_dates()
    count = 0
    for code, title, brief in briefs():
        with zipfile.ZipFile(out / f"{slug(code, title)}.zip", "w", zipfile.ZIP_DEFLATED) as z:
            z.writestr("COMPETITION.md", brief)
            z.writestr("README.md", readme(template, code, title, brief, due[code]))
        count += 1
    if count != 24:
        sys.exit(f"Expected 24 briefs, found {count}")
    print(f"Built {count} ZIPs in {out}")


if __name__ == "__main__":
    main()
