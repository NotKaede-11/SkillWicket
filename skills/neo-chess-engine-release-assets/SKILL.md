---
name: neo-chess-engine-release-assets
description: Find matching builds on a tagged official GitHub release and return download links, sizes and publisher-provided digests.
license: MIT
---

Use for finding release assets, not downloading or executing them.

## Saved command

With connected BrowserOS Neo tools, call `run_skill` with name
`neo-chess-engine-release-assets` and string inputs `releaseUrl` and
`assetContains`. Use the official upstream repository's exact release tag.
On `needs_agent`, continue from the returned page and step. On refusal or
unavailable fast execution, call `mark_skill_run` if supported and use the
manual workflow below.

## Manual workflow

Use `browser.open(releaseUrl)` and `page.snapshot()` through Neo's `run` tool
to inspect the release. Open its `expanded_assets` listing when the files
are collapsed and use `page.read()` to collect matching filenames, links,
sizes and published SHA-256 digests. Keep version, OS and instruction-set
variants separate. Mark missing sizes/digests as unavailable.

Return asset links without initiating downloads. A publisher's digest is
not a locally verified download hash. Close temporary listing pages when done.
