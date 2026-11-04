# Skillspindle

Reusable skills for coding agents: development, debugging, interface design
and verification.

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

## Use

Browse the table above and select a skill for your task. Each folder is
self-contained; the collection requires no installer or running service.

Copy the selected **whole skill folder**, including its references, metadata,
scripts and license when present, into your agent's skills directory. For Codex
this is normally `~/.codex/skills/<name>/`. Back up an existing skill before
replacing it. A fresh chat may be needed for discovery to update.

Invoke a skill with `$skill-name`, or let the host select it from its description.
Install only the skills relevant to your workflow. Skills provide instructions;
they do not install tools, plugins, services or background monitors.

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

Upstream credits: **Affaan Mustafa / ECC**, **Huang richao / agchk**
(`oh-my-agent-check` origin) and **Matt Pocock / skills**.
