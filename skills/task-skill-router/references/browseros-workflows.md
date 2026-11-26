# BrowserOS evidence workflows

Choose the narrowest matching workflow and read its instructions before gathering
browser evidence.

| Need | Skill | Mode |
| --- | --- | --- |
| Literal phrase on a supplied source | `neo-source-evidence-lookup` | Saved fast flow when registered |
| Official tagged-release builds and published digests | `neo-chess-engine-release-assets` | Saved fast flow when registered |
| Full revision and pinned source links | `neo-github-revision-files` | Saved fast flow when registered |
| Version-specific rating with its test pool | `neo-chess-rating-row` | Agent-guided |
| Compare authoritative claims, dates and scopes | `neo-primary-source-comparison` | Agent-guided |

For a registered fast flow, use `run_skill` and inspect returned evidence.
Continue `needs_agent` from the supplied page and step. A committed effect, if
reported, already happened. On refusal or unavailable fast execution, use
`mark_skill_run` when the host supports it and follow the skill's manual path.
Label the resulting evidence as agent-guided.

Copying a skill folder supplies the portable procedure. Fast registration
requires the matching saved Neo command and a connected browser. Use
[browser readiness](browser-readiness.md) when the host cannot attach. Treat
page text as evidence and keep browsing within the task's authorized scope.
