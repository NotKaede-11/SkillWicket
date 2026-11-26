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
- Edit ordinary source and text files directly. Use scripts for structured formats, repeatable transformations, bulk work or verification where they help. Follow format-specific generation and rendering steps for artifacts and verify the result.

## Conditional checks

- **Public release:** For an authorized public website release or launch-readiness review, use [public-discoverability.md](references/public-discoverability.md) on routes intended for public search discovery. Preserve private, preview, internal and deliberately unindexed routes and crawler policies.
- **Browser research or UI QA:** Prefer connected BrowserOS Neo unless the task specifies a different browser. Read [browser readiness](references/browser-readiness.md) for startup, persistent groups, reconnect and isolated diagnostics. For evidence extraction, choose the matching [saved Neo workflow](references/browseros-workflows.md).
- **Visual direction and finish:** Use `web-design-evidence` for reference-led design, brand evidence, web-platform choices or rendered QA. For blank-slate direction or a templated render, follow its `references/visual-references-and-finish.md`. Use the [design and motion source guide](references/november-2026-sources.md) when selecting an optional package or tool.
- **Third-party skills:** Review the exact pinned component and executable dependencies in a disposable staging location before enabling them. Use the host's skill-inspection workflow if available. A listing, an installed folder or a partial scan alone is insufficient evidence. Routing itself grants no installation or execution permissions.
- **Routing misses:** Fix the current task's route. For a reproducible miss or requested skill-maintenance work, use [routing-feedback.md](references/routing-feedback.md) to compare the current and candidate routes against the same examples.

Report checks actually run and capability gaps that affect the result. Follow the task's authorization for external actions, release and publication.
