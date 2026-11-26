---
name: neo-chess-rating-row
description: Look up CCRL engine-version rows while preserving time control, hardware, uncertainty, game counts and list date.
license: MIT
---

This is an agent-guided, read-only workflow, not an advertised fast flow.
With connected BrowserOS Neo tools, call `mark_skill_run` with name
`neo-chess-rating-row` when that saved skill is registered.

## Workflow

1. Inspect the supplied CCRL list or exact engine-detail page with
   `browser.open`, `page.read()` and bounded `page.snapshot()` calls. A
   snapshot can retain row/cell boundaries when Markdown flattens a table.
2. Read the displayed headers and actual row. Return exact engine version,
   CPU count, Elo, uncertainty, games, list date, time control and source URL.
   Distinct versions, hardware configurations and rating pools remain distinct.
3. For an oversized list, follow its exact engine-detail link and inspect the
   relevant fields there. Report timeouts, partial reads or ambiguous labels;
   a missing match on one page does not establish that an engine is unrated.

Keep standard chess, Blitz and Chess960 separate. Local match gains do not
become official list ratings. Successful navigation alone is not a verified row.
