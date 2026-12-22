# comps — Clief Notes competition pages (COMP #8–#18)

Plain-text captures of the **Competitions** module in the Clief Notes Skool classroom (*The Vault*), one file per competition. This folder is a reading archive: the page as published, not the deliverables.

- Source: `https://www.skool.com/cliefnotes/classroom/7634b927` — The Vault → Competitions
- Captured with the Decster Skool MCP; page text only
- Not included: the feedback ZIP attached to every page (see *What is not here*)
- 11 pages, 85,000 bytes of page text

## Contents

| File | # | Comp | Page holds |
|---|---|---|---|
| `COMP-08-THE-WILDCARD.md` | 8 | The Wildcard | Judging method, field lessons, 32-build roster |
| `COMP-09-THE-EDITOR.md` | 9 | The Editor | Judging write-up, named builds, feedback-file format |
| `COMP-10-THE-DIAGNOSTICIAN.md` | 10 | The Diagnostician | Judging write-up, what held up / what was missed |
| `COMP-11-THE-CARTOGRAPHER.md` | 11 | The Cartographer | How judging was done, results, field notes |
| `COMP-12-THE-AUDITOR.md` | 12 | The Auditor | Winner, three judges, the one rule that decided it |
| `COMP-13-THE-TRANSLATOR.md` | 13 | The Translator | Judging write-up, read of every repo, field lessons |
| `COMP-14-THE-CONTROL.md` | 14 | The Control | Results: 11 entries, both arms re-run, planted question |
| `COMP-15-THE-REBUILD.md` | 15 | The Rebuild | Judging write-up, named builds, feedback format |
| `COMP-16-THE-SIMULATOR.md` | 16 | The Simulator | Winner (Ian Titus, *The Skeptical Owner*) + credits |
| `COMP-17-THE-ONBOARDER.md` | 17 | The Onboarder | Judging write-up, session-based read, field lessons |
| `COMP-18-THE-PLANNER.md` | 18 | The Planner | Results, credits, closing write-up |

Each page ends with a short brief for the *next* move — the entries, the pushes, or the cadence change — so the pages read as a series, not as isolated announcements.

## File format

YAML frontmatter, then the page body verbatim in Markdown:

```yaml
---
title: 📦 COMP #12: THE AUDITOR   # as published, emoji included
comp: 12                          # competition number, for sorting
lesson_id: b3e69c97b0454fa19a133e9388a02fe2
url: https://www.skool.com/cliefnotes/classroom/7634b927?md=b3e69c97b0454fa19a133e9388a02fe2
published: true
---
```

- `comp` is the sort key; the filename prefix repeats it so `ls` orders correctly.
- `lesson_id` is the Skool lesson id, the same value as the `md=` query parameter — a stable handle for re-fetching one page.
- Bodies are untouched: headings, emoji, links and the judges' phrasing are as they went out.

## What is not here

- **Attachment ZIPs.** Every page carries one feedback package (roster, per-entrant files, results). They live on Skool and are downloaded from the page, not from this folder.
- **Comps #1–#7.** The Competitions module opens at #8; earlier rounds are not in the classroom, so there was nothing to capture.
- **Comments.** Community replies under each page are not part of the capture.

Two formatting notes: COMP #12's section headings arrived as plain lines rather than `##` headings and were left that way, and some pages reference names or repos that have since gone private (the captures note this where the original did).

## Adding a competition

New comps are posted to the same module. Fetch the page with `skool_get_lesson` (course `7634b927`), keep the body verbatim and drop the `## Resources` trailer the fetch appends, then name the file `COMP-<NN>-<TITLE>.md` with frontmatter as above — `comp`, `lesson_id`, `url`, `published`.
