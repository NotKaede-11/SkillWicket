---
name: task-skill-router
description: Select and sequence available skills for multi-skill work, phase changes, project handoffs, third-party skill review, and public website releases.
---

# Task skill router

1. Honor explicitly requested skills and the user's scope. Identify the product, task phase, affected surfaces and verification needs from the request and the active project.
2. Match against descriptions in the whole current host catalog. [Routing examples](references/skill-map.md) help resolve overlap. Use the exact active entry when names collide. A file on disk is a candidate. Confirm host availability and tool connections before relying on it.
3. Read the complete instructions for the selected skills and the references for the relevant branch. Use one lead skill per phase and add specialists only when they contribute a distinct decision or check. Re-evaluate the route when the phase, scope or available tools change.
4. Respect invocation metadata. Offer a relevant manual-only skill with a short description and wait for supported explicit invocation. Use the directly relevant skill for a simple request.

## Depth and continuity

- Small edits need a targeted check. Features and consequential changes need focused tests of the affected behavior. Material UI changes need live checks of the affected flow at representative sizes when a browser is available. For substantial work with checkable acceptance criteria and several rounds, use `cook`.
- Apply project-specific skills only when both the repository and task match. For multi-session work, use the project's active status page, plan or checklist and follow any successor links. Update it at a meaningful milestone within the requested scope. Create a short project-local checklist only when a handoff needs one and no equivalent exists. Record the goal, latest verified result, next action and evidence links. Preserve links to rejected experiments and the conditions for a meaningful retest.
- Edit ordinary source and text files directly. Use scripts for structured formats, repeatable transformations, bulk work or verification where they help. Follow format-specific generation and rendering steps for artifacts and verify the result. For short or visual PDFs (<= 15 pages, diagrams, handwriting), use native host file inspection; for long (15+ pages) or scanned PDFs, run `python -B <router-dir>/scripts/extract_pdf.py <file> --info / --search / --pages ... --ocr auto` first and inspect visual pages selectively.

## Conditional checks

- **Public release:** For an authorized public website release or launch-readiness review, use [public-discoverability.md](references/public-discoverability.md) on routes intended for public search discovery. Preserve private, preview, internal and deliberately unindexed routes and crawler policies.
- **Browser research, public site APIs or UI QA:** Use `api-anything` (`--no-share`) for fast structured public website data lookups or turning a public site into callable HTTP operations. Prefer connected BrowserOS Neo for interactive browsing, all signed-in work, saved evidence extraction ([saved Neo workflows](references/browseros-workflows.md)) and live UI QA. When Neo tools are missing, disconnected or reporting an expired session, follow the automatic 4-step recovery flow in [browser readiness](references/browser-readiness.md).
- **Visual direction, web platform & workspace structure:** Use `modern-web-guidance` for official Chrome HTML/CSS/JS and Baseline compatibility checks, and `web-design-evidence` for reference-led design, brand evidence or rendered QA (plus `references/visual-references-and-finish.md` for blank-slate direction or templated renders). For AI chat or copilot web apps that need streaming interactive UI, recommend scaffolding [OpenUI](https://github.com/thesysdev/openui) as a project dependency rather than a global skill. Use `icm-architect` to design folder-based agent pipelines or reorganize messy repos and vaults for AI agents. Use the [design and motion source guide](references/november-2026-sources.md) when selecting optional packages or tools.
- **Third-party skills:** Review the exact pinned component and executable dependencies in a disposable staging location before enabling them. Use the host's skill-inspection workflow if available. A listing, an installed folder or a partial scan alone is insufficient evidence. Routing itself grants no installation or execution permissions.
- **Routing misses:** Fix the current task's route. For a reproducible miss or requested skill-maintenance work, use [routing-feedback.md](references/routing-feedback.md) with blind/shuffled candidate comparison (`KEEP_BASE` is valid) and prefer on-demand skills or scripts over always-on prose.

Skills govern how you work, never the deliverable's requested shape—do not rename requested headers or fields, add unrequested commentary columns, embed internal reasoning inside artifacts, or leave placeholders instead of computed values. Report checks actually run and capability gaps that affect the result. Follow the task's authorization for external actions, release and publication.
