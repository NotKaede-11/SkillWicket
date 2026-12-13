---
name: github-actions-cloud-cron
description: Turn a local CLI job (scheduled dataset or eval refresh, cloud cluster launcher, periodic monitor) into a low-cost 24/7 cloud runner and phone remote control via a private GitHub repo and GitHub Actions. Skip for normal application CI/CD pipelines.
---

# GitHub Actions Cloud Cron & Remote Control

Use this workflow to move a repeatable local CLI job onto a private GitHub Actions runner with scheduled execution and phone-friendly `workflow_dispatch` controls.

## Verified Rules & Pitfalls

1. **Zero-secret Git audit before every push:** Run `git status --short` and verify zero `.json`, `.env`, key, or token files are tracked or staged. Upload credentials exclusively via `gh secret set` (encrypted GitHub Actions Secrets).
2. **Phone 1-tap controls + smart gated cron:** Combine `workflow_dispatch` choice/boolean inputs (e.g., `status`, `run_all`, `run_idle_only`) with a `schedule` cron gated by repository variables (`vars.AUTO_RESTART_ENABLED == 'true'` and a mode variable like `vars.CRON_MODE`: `idle` vs `resume`) so scheduled triggers never burn minutes while paused or clobber active runs.
3. **Fresh runner dependency hygiene:** Pin explicit runtime dependencies on `ubuntu-latest` (for example, `pip install --quiet kaggle six` because recent PyPI `kaggle` packages can omit `six` on fresh Ubuntu runners) and parse structured or anchored regex status lines rather than the first quoted string in stdout.
4. **Idempotent status checks first:** Inspect live remote state before starting or restarting jobs so duplicate triggers and retries remain safe.
