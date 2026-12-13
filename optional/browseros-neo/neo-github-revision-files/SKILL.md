---
name: neo-github-revision-files
description: Resolve a public GitHub tag or branch to a full 40-character commit hash in one BrowserOS Neo run call and build commit-pinned blob URLs.
license: MIT
---

Use to pin a moving branch or tag to its exact 40-character commit SHA and construct reproducible file links.

## Workflow

1. Call `mark_skill_run` with `name: "neo-github-revision-files"` if supported.
2. In one `run` call, open the supplied GitHub tree or commit URL via `browser.open(url)`, extract the full 40-character commit SHA via `page.read()` or `page.evaluateInPage()`, construct commit-pinned blob URLs for the requested relative paths (marked unopened), and close the tab in `try / finally` with `page.close()`.
3. Return the full commit SHA and pinned URLs, noting that file contents require separate inspection.

## Guardrails

- Keep this shortcut focused on commit pinning; inspect file contents separately before making implementation or license claims.
