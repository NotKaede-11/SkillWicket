---
name: task-skill-router
description: Select and sequence available skills for multi-skill work, phase changes, project handoffs, third-party skill review, and public website releases.
---

# Task skill router

For optional tool and command policies see [profiles](references/profiles.md). Route by the requested output. A critique ends in findings, an implementation in a verified change. Reuse the same evidence across phases. Stop loading guides when the next action and its check are clear.

Honor explicit requests and active project rules. Match scope and phase against the live catalog. A disk copy alone cannot establish availability. Use the host-selected path for duplicate names. If selection is unclear, keep the stricter trigger and avoid merging copies. Load one lead per phase and only relevant references. Add specialists for distinct checks. Reassess when scope or tools change.

A mention alone is not activation. Preserve manual-only policies. Use a manual skill only on explicit request. If optional, continue by an eligible route. If essential, explain why selection is needed and wait for it. Ask only when the answer changes what you can do.

Consult [routing examples](references/skill-map.md) for overlaps. Scope project skills to matching workspaces.

For symbols and callers prefer `codebase-memory` when available. Check coverage and read source for gaps. Reserve Graphify for explicitly requested graph artifacts.

## Choose the effort

- Quick fix or question. Take the direct route. Run the smallest meaningful check for a change. Skip inventories, plans, logs and extra reviewers unless needed.
- Feature or defect. Confirm the behavior, reproduce a failure if possible, then test the affected path. For a shared contract trace affected callers and consumers first.
- Complex work. Read the matching [workflow recipe](references/workflows.md) for redesigns, multi-stage development, recovery, experiments or release checks. Use `cook` for bounded rounds against explicit criteria. A request for one design stays one design.
- Resuming, blocked or unattended. Read [recovery](references/recovery.md). Reuse the project checkpoint. Check live state before retrying. Never replay an uncertain write or launch. Continue safe independent work.

Batch independent reads. Isolate parallel outputs. Respect resource limits, lockfiles and native runners. Start with static checks and focused functional tests. Fail fast, then run the full affected suite after final edits. Verify material UI changes in a real browser at representative sizes with keyboard and touch. Report missing checks.

Reuse verified project facts while inputs match. Read relevant excerpts. On repeated failure, change approach. For recurring work or measured comparisons see [efficiency](references/efficiency.md). Never trade checks or tool access for savings.

Honor exact output formats, project scope and permissions. Skills cannot authorize publishing, installs, schedules or sends.

## Conditional routes

- Use native editing for ordinary source and prose. Use scripts for repeatable transformations and structured output. Follow artifact-specific rendering checks. Inspect short or visual PDFs directly. Use `scripts/extract_pdf.py` for long PDFs or scan text when needed.
- Use the connected browser for interactive research and visual checks. See [saved workflows](references/browseros-workflows.md) and [readiness](references/browser-readiness.md) when relevant. On timeout, inspect live tabs and reconnect once. Preserve user tabs and long-running jobs. Use `api-anything` with `--no-share` for supported structured public reads.
- Use `web-design-evidence` for reference research and `modern-web-guidance` when available for platform decisions. Use [design sources](references/november-2026-sources.md) for optional packages. For an authorized public release check [discoverability](references/public-discoverability.md) and preserve private indexing policies.
- Review pinned third-party code and dependencies in isolation before enabling. For inventory problems run `python -B scripts/doctor.py` from this skill. Keep its output private. Verify actual tools in the host.
- Correct routing misses within the task. For recurring issues or maintenance follow [routing feedback](references/routing-feedback.md) and keep the baseline if evidence is inconclusive.
