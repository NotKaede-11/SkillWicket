---
name: neo-docs-changelog-check
description: Check 2 to 4 official docs, changelog, or pricing pages in parallel via Promise.all in BrowserOS Neo for version changes, breaking changes, or deprecations.
license: MIT
---

Use to verify current release notes, breaking changes, deprecations, or plan/pricing updates across 2 to 4 official pages in one parallel call.

## Workflow

1. Call `mark_skill_run` with `name: "neo-docs-changelog-check"` if supported.
2. In one `run` call, open 2 to 4 official URLs concurrently via `Promise.all(urls.map(u => browser.open(u)))`, extract relevant passages via `page.grep(term, { over: "read", limit: 25 })` or filtered `page.read()`, and close all temporary tabs in `try / finally` with `Promise.all(pages.map(p => p.close()))`.
3. Report exact version numbers, release dates (or note when missing), breaking changes, and resolved source links.

## Guardrails

- Strictly read-only; never guess unstated release dates or deprecations.
