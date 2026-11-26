# Skillspindle

Reusable skills for coding agents covering development, debugging, interface
design, research and verification.

Each skill has a Markdown entrypoint at `skills/<name>/SKILL.md`. Supporting
references are bundled with the skill and loaded only when relevant.

## Skills

| Skill | Purpose |
| --- | --- |
| [Offline sync integrity](skills/offline-sync-integrity/SKILL.md) | Durable mutation queues, replay-safe writes and calendar boundaries |
| [Local AI pipelines](skills/local-ai-pipelines/SKILL.md) | Validated generation, bounded repairs, inference queues and recovery |
| [Transactional conversations](skills/transactional-conversations/SKILL.md) | State transitions, confirmation guards and consistent dispatch |
| [Windows launchers](skills/windows-launchers/SKILL.md) | Reliable setup scripts, shortcuts and local process lifecycle |
| [Electron vault safety](skills/electron-vault-safety/SKILL.md) | Filesystem containment, recoverable operations and persistence |
| [Compact interface design](skills/compact-interface-design/SKILL.md) | Useful information density and responsive operational interfaces |
| [Static site integrity](skills/static-site-integrity/SKILL.md) | Generated content, asset hashing, metadata and privacy boundaries |
| [Experiment evidence](skills/experiment-evidence/SKILL.md) | Reproducible comparisons, remote test kits and result interpretation |
| [Agent architecture audit](skills/agent-architecture-audit/SKILL.md) | Trace failures across an agent application's actual pipeline |
| [Diagnosing bugs](skills/diagnosing-bugs/SKILL.md) | Reproduce failures and verify corrections at the failing boundary |
| [Development log](skills/development-log/SKILL.md) | Keep plans, decisions, test evidence and handoffs consistent |
| [Task skill router](skills/task-skill-router/SKILL.md) | Select available skills by phase and check public release readiness |
| [Cook](skills/cook/SKILL.md) | Iterate with a fixed rubric and a bounded verification loop |
| [Motion graphics](skills/motion-graphics/SKILL.md) | Choose and verify motion, 3D and launch-film workflows |
| [Logo design](skills/logo-design/SKILL.md) | Design and verify original marks at practical sizes |
| [Frontend design](skills/frontend-design/SKILL.md) | Build a visual direction grounded in the subject and audience |
| [Frontend accessibility](skills/frontend-a11y/SKILL.md) | Verify semantic, keyboard and focus behavior in React interfaces |
| [Web interface guidelines](skills/web-design-guidelines/SKILL.md) | Review frontend source against a published checklist |
| [Web design evidence](skills/web-design-evidence/SKILL.md) | Gather references, map brand tokens and check rendered UI |
| [Security review](skills/security-review/SKILL.md) | Inspect application trust and permission boundaries |
| [Blast radius](skills/blast-radius/SKILL.md) | Test assumptions about shared contracts and downstream behavior |
| [Codebase memory](skills/codebase-memory/SKILL.md) | Trace code structure using graph coverage and source evidence |
| [Local memory](skills/local-memory/SKILL.md) | Recall durable preferences and decisions through optional local text search |
| [Hindsight](skills/hindsight/SKILL.md) | Explicitly review and record durable project lessons |
| [Neo Source Evidence Lookup](skills/neo-source-evidence-lookup/SKILL.md) | Find a phrase with its primary-source context |
| [Neo Engine Release Assets](skills/neo-chess-engine-release-assets/SKILL.md) | Locate official builds and published checksums |
| [Neo GitHub Revision Files](skills/neo-github-revision-files/SKILL.md) | Pin source links to a resolved repository commit |
| [Neo Chess Rating Row](skills/neo-chess-rating-row/SKILL.md) | Read version-specific ratings with their test pool |
| [Neo Primary Source Comparison](skills/neo-primary-source-comparison/SKILL.md) | Compare authoritative claims with version context |

Browser workflows require connected BrowserOS Neo tools. Saved fast flows are
optional; the portable instructions include agent-guided fallbacks. Rating
lookup and source comparison intentionally require agent review.

## Use

Browse the table above and select a skill for your task. Each folder contains
its workflow and local references. Tool-specific workflows use the relevant
host connection when available.

Copy the selected **whole skill folder**, including its references, metadata,
scripts and license when present, into your agent's skills directory. For Codex
this is normally `~/.codex/skills/<name>/`. Back up an existing skill before
replacing it. A fresh chat may be needed for discovery to update.

Invoke a skill with `$skill-name`, or let the host select it from its description.
Invoke manual-only skills such as `$hindsight` explicitly. Install only the
skills relevant to your workflow. The router's
[source guide](skills/task-skill-router/references/november-2026-sources.md)
covers optional integrations such as Impeccable and the UI UX Pro Max catalog.

## Validation and credits

Run `python -B scripts/validate.py` to check this collection's metadata, local
links and selected privacy patterns. See [validation.md](docs/validation.md) for
the scope and limits of those checks.

- [Design notes](docs/design-notes.md)
- [Skill structure](docs/skill-updates.md)
- [Contributing](CONTRIBUTING.md)
- [Third-party notices](THIRD_PARTY_NOTICES.md)

## License

Newly authored material is available under the [MIT license](LICENSE).
Included adaptations retain their upstream copyright notices and licenses;
see [third-party notices](THIRD_PARTY_NOTICES.md).
