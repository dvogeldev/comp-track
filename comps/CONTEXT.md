# Past competitions - COMP 8 to COMP 18

One job: keep the published page of each past competition. The text is an exact copy.

```mermaid
flowchart LR
  Q["A question about a past round"] --> I["Find the file in _index.md"] --> F["Read one COMP file"]
```

## How to read
1. Find the competition in [_index.md](_index.md).
2. Read one file. The full folder is too large for one task.

## File format

- The name is `COMP-<NN>-<TITLE>.md`.
- `comp` is the number and the sort key.
- `lesson_id` is the Skool lesson. It is the same value as `md=` in `url`.
- `published` shows if the page was public.
- `description` tells you what the page contains. The index shows it.

## How to add a competition
1. Get the page with `skool_get_lesson` of the Decster Skool MCP, course `7634b927`.
2. Keep the body as it is. Remove the `## Resources` part at the end.
3. Add the frontmatter fields above and `title`.
4. Run `python -I _tools/index.py comps`.

## Check
A person compares the new file with the public page.
