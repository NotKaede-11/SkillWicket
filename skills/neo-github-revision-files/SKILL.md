---
name: neo-github-revision-files
description: Resolve a public GitHub tag or branch to a full commit and construct pinned links for selected source or notice paths.
license: MIT
---

Use to keep source comparisons on an exact revision. Reading the files is
a separate evidence step; constructed links are not existence or content checks.

## Saved command

With connected BrowserOS Neo tools, call `run_skill` with name
`neo-github-revision-files` and string inputs `repoUrl`, `revision` and
`paths`. Supply one to four relative paths separated by commas or newlines.
The result includes the full commit and `filesJson`, whose entries are marked
`not_opened`. Parse the JSON before presenting the links.

On `needs_agent`, continue from the supplied state. On refusal or unavailable
fast execution, call `mark_skill_run` if supported and use the manual workflow.

## Manual workflow

Use `browser.open` on the repository's tree/revision page, then
`page.snapshot()` and `page.read()` to observe its full commit link. Build
blob links from that observed commit and the supplied relative paths. If the
commit cannot be confirmed, report it unresolved rather than treating an
input hash or moving branch as independently verified.

Keep file content, compatibility and redistribution findings separate from
revision resolution. This workflow neither clones repositories nor downloads files.
