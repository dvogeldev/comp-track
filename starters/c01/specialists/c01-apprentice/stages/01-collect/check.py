"""Stage 01 check. Usage: check.py RUN_FOLDER. Exits 0 on pass, 1 on fail."""
import re
import sys
from datetime import date
from pathlib import Path

notes = Path(sys.argv[1]) / "01-notes.md"
if not notes.is_file():
    sys.exit("01-notes.md is missing")

text = notes.read_text(encoding="utf-8")
problems = []

if not re.search(r"^Client:[ \t]*\S", text, re.M):
    problems.append("no client: add a line such as 'Client: Poppy Press'")

week = re.search(r"^Week:[ \t]*(\S+)", text, re.M)
try:
    date.fromisoformat(week.group(1) if week else "")
except ValueError:
    problems.append("no valid week: add a line such as 'Week: 2027-02-01'")

if not re.search(r"^Done:[ \t]*\n(?:[ \t]*\n)*- \S", text, re.M):
    problems.append("nothing under 'Done:': add at least one '- ' item")

if problems:
    sys.exit("\n".join(problems))
