"""Check that a round's brief, rubric and announcement agree.

Usage: python -I _tools/check_rounds.py            check every round, write nothing
       python -I _tools/check_rounds.py c01        check one round before it opens

With a round, this also needs every placeholder filled in, and it writes
check.md in the round folder: first line "pass" or "fail: <why>".
Exit code 1 means that something is wrong.
"""
import re
import sys
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PLACEHOLDER = re.compile(r"\[[A-Z][A-Z ,]+\]")


def dates():
    """Return {code: (opens, due, results)} from the schedule table."""
    text = (ROOT / "_shared" / "schedule.md").read_text(encoding="utf-8")
    rows = re.findall(r"^\| (C\d\d) \| [^|]+ \| (\w+ \d+) \| (\w+ \d+) \| (\w+ \d+) \|$", text, re.M)
    return {
        code: [datetime.strptime(f"{day} 2027", "%b %d %Y") for day in days]
        for code, *days in rows
    }


def find(pattern, text):
    match = re.search(pattern, text, re.M)
    return match[1].strip() if match else None


def problems(folder, schedule):
    code = folder.name[:3].upper()
    texts = {}
    for name in ("brief", "rubric", "announcement"):
        path = folder / f"{name}.md"
        if not path.is_file():
            return [f"{name}.md is missing"]
        texts[name] = path.read_text(encoding="utf-8")
    brief, rubric, post = texts["brief"], texts["rubric"], texts["announcement"]
    found = []

    for label, pattern in (
        ("job", r"^\*\*The job:\*\* (.+)$"),
        ("ICM skill", r"^- \*\*ICM:\*\* (.+)$"),
        ("EdubaWare skill", r"^- \*\*EdubaWare:\*\* (.+)$"),
        ("disqualifier", r"^\*\*Disqualifier:\*\* (.+)$"),
    ):
        value = find(pattern, brief)
        if not value:
            found.append(f"the brief has no {label}")
            continue
        for name in ("rubric", "announcement"):
            if value.lower() not in texts[name].lower():
                found.append(f"the {label} in {name}.md does not match the brief")

    weights = re.findall(r"([^;(]+) \((\d+)\)", find(r"^\*\*What carries the weight:\*\* (.+)$", brief) or "")
    if sum(int(points) for _, points in weights) != 100:
        found.append("the points in the brief do not add up to 100")
    for name, points in weights:
        if f"**{name.strip()}** | {points} ".lower() not in rubric.lower():
            found.append(f"the rubric does not score '{name.strip()}' for {points}")

    fault = find(r"Plant the fault: (.+)$", rubric)
    if not fault:
        found.append("the rubric has no planted fault")
    elif fault.lower() in (brief + post).lower():
        found.append("the planted fault is visible to entrants")

    if code not in schedule:
        found.append("the round is not in the schedule")
    else:
        for label, day in zip(("Opens", "Closes", "Results and your personal feedback"), schedule[code]):
            if f"- {label}: Wednesday, {day:%B} {day.day}, 2027" not in post:
                found.append(f"the '{label}' date does not match the schedule")
    return found


def main():
    schedule = dates()
    if len(sys.argv) > 1:
        folders = sorted((ROOT / "rounds").glob(f"{sys.argv[1].lower()}*/"))
        if len(folders) != 1:
            sys.exit(f"No single round matches '{sys.argv[1]}'")
        folder = folders[0]
        found = problems(folder, schedule)
        for name in ("brief", "rubric", "announcement"):
            path = folder / f"{name}.md"
            text = path.read_text(encoding="utf-8") if path.is_file() else ""
            found += [f"{name}.md still has {blank}" for blank in PLACEHOLDER.findall(text)]
        verdict = f"fail: {'; '.join(found)}" if found else "pass"
        (folder / "check.md").write_text(verdict + "\n", encoding="utf-8")
        print(f"{folder.name}: {verdict}")
        sys.exit(1 if found else 0)

    folders = sorted((ROOT / "rounds").glob("c*/"))
    failed = 0
    for folder in folders:
        for problem in problems(folder, schedule):
            print(f"{folder.name}: {problem}")
            failed += 1
    missing = len(schedule) - len(folders)
    if missing:
        print(f"{len(schedule)} rounds in the schedule, {len(folders)} folders")
    print(f"{len(folders)} rounds checked, {failed} problems")
    sys.exit(1 if failed or missing else 0)


if __name__ == "__main__":
    main()
