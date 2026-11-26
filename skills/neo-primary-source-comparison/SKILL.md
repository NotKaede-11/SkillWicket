---
name: neo-primary-source-comparison
description: Compare a technical or service-policy claim across primary sources and preserve dates, versions, disagreements and unresolved evidence.
license: MIT
---

Use for a question requiring comparison across sources. Literal phrase
lookup and release-asset listing have narrower workflows.

This is an agent-guided, read-only workflow. With connected BrowserOS Neo
tools, call `mark_skill_run` with name `neo-primary-source-comparison` when
that saved skill is registered.

## Workflow

1. Identify the question and two to five relevant primary sources. Use
   `browser.open`, `page.read()`, `page.snapshot()` or focused `page.grep()`
   calls in bounded steps. Inspect surrounding context before citing a match.
2. For each claim, record the source URL, publisher, version/revision or plan,
   displayed publication/update date, and the proposition actually supported.
   Keep community reports and inference distinguishable from primary facts.
3. Compare contradictions and scope differences before returning a supported,
   contradicted or unresolved conclusion. Use concise evidence and direct
   links. Missing dates, blocked pages and unanswered questions stay explicit.

Refresh changing prices, quotas and availability. Keep code, model-weight
and dataset grants distinct when relevant. This workflow does not initiate
downloads, messages, account changes, purchases, compute or publication.
