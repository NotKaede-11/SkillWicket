# Validation and recovery

Run these commands from the repository with Python 3.11 or later. The tests use the standard library and a local Git fixture. No account or external model is required.

```sh
python -B scripts/validate.py
python -B install.py --doctor
python -B -m unittest discover -s tests -v
python -B install.py --target .local/preview --packs core,browseros-neo,domain-specialists,tool-companions --dry-run
```

CI runs these checks on Windows and Linux with Python 3.11 and 3.13. The suite installs into temporary directories only. The validator checks this collection's single-line metadata, names, references, catalog entries, selected private paths and credential patterns. Inspect filenames, content and release archives separately. Keep personal fixtures, reports, observations and backups outside the checkout. A passing scan cannot certify privacy.

## Diagnose without installing

Use `python -B install.py --doctor --target PATH --json` with the directory containing skill folders. To compare roots, run `python -B skills/task-skill-router/scripts/doctor.py --root PATH1 --root PATH2`. Reports contain local paths. They flag duplicate names, conflicting policies and missing direct references. Duplicate names are advisory. Missing roots, unreadable or unknown entries and missing references fail the check. Verify availability in a fresh host session before depending on a tool.

## Update and recover

- Use a dedicated skills directory outside version control. Preview with an explicit target and packs. Review local edits and triggers before using `--replace NAME`. The installer recognizes simple metadata only. Retain custom policies locally when a merge is needed.
- Upstream staging uses a sibling `.skillspindle-upstream` directory. A preview cannot inspect a checkout that does not exist. Stage first with `--clone-upstream KEY` and no `--install-upstream`. Bundled packs in the same command still apply. Review the checkout, then add `--pin KEY=SHA` with its full lowercase commit and `--install-upstream`. A pin checks HEAD and never switches revisions. Review the source independently. When core and the extended engineering pack both supply TDD, core wins. Other duplicate names stop the plan.
- Copies are verified by file names and content hashes. Keep the sibling `.skillspindle-backups` directory private. A v2 manifest is written before swapping folders. A missing `complete` marker can indicate an interruption. Stop simultaneous writers, inspect live state and preview recovery with `python -B install.py --uninstall "path/to/install_manifest.json" --dry-run`. Run without the preview flag only for your own trusted manifest at its original location.
- Rollback preflights every entry and retains displaced copies. If content changed or a required backup is missing, preserve current work and reconcile it manually. For older manifests, inspect and restore backups by hand. Hashes detect content drift, not authorship. External checkouts and optional package installs are separate from rollback.

## Evaluate routing changes

1. Freeze the model, tools, context and budget. Use `python -B scripts/evaluate.py --prompts --split dev` for development. Keep holdout prompts unseen until the candidate is frozen. Use fresh equivalent sessions for both versions.
2. Have a reviewer label observed actions against `tests/routing-cases.json`. Store observations privately as a JSON array with one object per case. Use `id`, `effort`, `actions` (labels), `seconds` (positive wall time), `tools` (call count), `interruptions` and `checks_passed`. Set the last field to true only after verifying the predefined acceptance checks, including required tests. Preserve the evidence privately. The scorer trusts reviewer labels.
3. Supply either a positive integer `tokens` from host telemetry or a nonempty `usage` array of disjoint call counters. For example, `[{"input":120,"output":12},{"input":20,"output":3}]` contributes 155 tokens. Include all model calls and retries. See [measurement guidance](../skills/task-skill-router/references/efficiency.md). Skip comparison if measurements are missing.
4. Run `python -B scripts/evaluate.py --split holdout --base BASE.json --candidate CANDIDATE.json`. Deltas are candidate minus baseline. Missing or failed checks on either side, any candidate routing error, a slower case or any higher aggregate cost yield `KEEP_BASE`. Otherwise more passes, fewer tokens or less elapsed time yield `REVIEW`. Repeat noisy measurements and inspect evidence before adoption. No model calls or promotions occur.

Fixture results test the scorer itself. Measure real speed and token use separately.
