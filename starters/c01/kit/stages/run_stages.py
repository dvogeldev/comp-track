"""Run a specialist's stage checks in order and stop at the first failure.

Usage: python3 kit/stages/run_stages.py SPECIALIST RUN_FOLDER [--through NN]

Every folder in SPECIALIST/stages needs:
  stage.md   with the sections In, Do, Out and Check, all filled in
  check.py   takes the run folder and exits non-zero, with a reason, on failure
"""
import argparse
import re
import subprocess
import sys
from pathlib import Path

PARTS = ("In", "Do", "Out", "Check")


def unfinished_parts(stage):
    """Return the sections of stage.md that are missing, empty or still TODO."""
    path = stage / "stage.md"
    text = path.read_text(encoding="utf-8") if path.is_file() else ""
    sections = {}
    current = None
    for line in text.splitlines():
        heading = re.match(r"##\s+(.+?)\s*$", line)
        if heading:
            current = heading.group(1)
            sections[current] = ""
        elif current:
            sections[current] += line + "\n"
    return [
        part
        for part in PARTS
        if not sections.get(part, "").strip()
        or sections[part].strip().startswith("TODO")
    ]


def problem_with(stage, run_folder):
    """Return why this stage cannot pass, or None if it passes."""
    unfinished = unfinished_parts(stage)
    check = stage / "check.py"
    problems = []
    if unfinished:
        problems.append("stage.md is not finished: " + ", ".join(unfinished))
    if not check.is_file():
        problems.append("there is no check.py")
    if problems:
        return "\n".join(problems)
    result = subprocess.run(
        [sys.executable, str(check), str(run_folder)],
        capture_output=True,
        text=True,
    )
    if result.returncode:
        return (result.stderr or result.stdout).strip() or "check failed, no reason given"
    return None


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("specialist", type=Path)
    parser.add_argument("run_folder", type=Path)
    parser.add_argument("--through", help="stop after this stage number, such as 01")
    args = parser.parse_args()

    if not args.run_folder.is_dir():
        sys.exit(f"STOP: run folder not found: {args.run_folder}")

    folder = args.specialist / "stages"
    stages = sorted(p for p in folder.iterdir() if p.is_dir()) if folder.is_dir() else []
    if not stages:
        sys.exit(f"STOP: no stages found in {folder}")
    numbers = [stage.name.split("-")[0] for stage in stages]
    if args.through and args.through not in numbers:
        sys.exit(f"STOP: no stage numbered {args.through}. Stages: {', '.join(numbers)}")

    for number, stage in zip(numbers, stages):
        problem = problem_with(stage, args.run_folder)
        if problem:
            print(f"STOP at {stage.name}")
            for line in problem.splitlines():
                print(f"  - {line}")
            sys.exit(1)
        print(f"PASS {stage.name}")
        if number == args.through:
            break


if __name__ == "__main__":
    main()
