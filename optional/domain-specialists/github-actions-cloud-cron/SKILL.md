---
name: github-actions-cloud-cron
description: Move a local CLI job (scheduled dataset/eval refresh, cloud launcher) to a 24/7 private GitHub Actions cron with phone remote control. Skip normal app CI/CD.
---

# GitHub Actions Cloud Cron & Remote Control

Use this workflow to move a repeatable local CLI job onto a private GitHub Actions runner with scheduled execution and phone-friendly `workflow_dispatch` controls.

## Verified Rules & Pitfalls

1. Check staged and tracked paths for credentials, key material and private configuration. Use a secret scanner with redacted output. Avoid printing secrets. Use protected inputs and least privilege. Only configure secrets, schedules or dispatches with authorization.
2. **Phone 1-tap controls + smart gated cron:** Combine `workflow_dispatch` choice/boolean inputs (e.g., `status`, `run_all`, `run_idle_only`) with a `schedule` cron gated by repository variables (`vars.AUTO_RESTART_ENABLED == 'true'` and a mode variable like `vars.CRON_MODE`: `idle` vs `resume`) and start paused. Check the gate before allocating a runner. Use a concurrency group to protect active work and verify the plan's minute budget.
3. **Fresh runner dependency hygiene:** Pin explicit runtime dependencies on `ubuntu-latest` (for example, a reviewed dependency lock because recent PyPI `kaggle` packages can omit `six` on fresh Ubuntu runners) and parse structured or anchored regex status lines rather than the first quoted string in stdout.
4. **Idempotent status checks first:** Inspect live remote state before starting or restarting jobs and confirm the run ID and status afterward. On ambiguous output or a timeout, reconcile against live state before another action. Never relaunch an unresolved job.
