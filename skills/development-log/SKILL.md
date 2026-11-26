---
name: development-log
description: Maintain development plans, experiment records, decisions and handoffs during substantive engineering work. Use when implementation or supplied test evidence changes the recorded state of a project.
---

# Development log

Keep the current plan, status and supporting evidence consistent. Use existing
records and their successor links rather than imposing new filenames or creating
duplicate plans. Logging a task does not authorize another experiment or
external action.

## Start from current evidence

Read the active plan, current status and relevant implementation or experiment
report. Consult deferred work when a candidate is rejected, retried or reassessed.
Use repository discovery instructions for code claims. Historical notes provide
context, not proof of current binaries or a remote job's live state.

Confirm that project-specific instructions apply to the current repository
and task. For work that needs a handoff, use the established status entry
point. If none exists, create a short project-local checklist with the goal,
latest verified result, next action and evidence links.

## Update at meaningful milestones

After implementation, package validation, result review or a decision, update
the existing report with scope, changed artifacts, checks actually run, results
and limitations. Synchronize the plan and current status, then record the next
unmet gate. Keep kit preparation, local verification, remote execution,
acceptance and release readiness distinct.

Preserve earlier decisions as history. Link rejected or deferred experiments
to their original evidence and record the conditions for a meaningful retest.
Use the host-supplied date and timezone. A running job needs a new entry only
when its state or evidence changes materially.

## Keep conclusions traceable

Identify inputs and comparison settings from immutable manifests when available.
Record observed results, statistical status, actual stop reason and the user's
decision independently. An inconclusive result can inform a development choice
without becoming a statistical success.

When preparing or reviewing a remote test kit, dataset, model replacement or
recovery artifact, read
[references/measurement-checks.md](references/measurement-checks.md).

## Finish with a usable handoff

Check that the edited records agree on baseline, state, dates and next action.
Verify links and reconcile copied counts. Record unavailable evidence rather than
checking off tests that were not run. Keep notes repository-relative and exclude
credentials, personal paths and unrelated workspace information.

Summarize the change, verification, remaining limits and next step. This skill
maintains records during authorized work; it is not a background monitor and
does not start jobs, commit changes or publish releases by itself.
