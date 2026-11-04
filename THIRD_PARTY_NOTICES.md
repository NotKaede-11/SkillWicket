# Third-party notices

Skillspindle's root MIT license covers newly authored material. The components
listed below retain their own upstream copyright notices and license terms.

| Component | Upstream attribution | License |
| --- | --- | --- |
| `skills/agent-architecture-audit/` | [Affaan Mustafa / affaan-m/ECC](https://github.com/affaan-m/ECC/blob/8321021c54d670126ce3b2969d5deb880b4b0c2a/skills/agent-architecture-audit/SKILL.md) | [MIT, Affaan Mustafa](skills/agent-architecture-audit/LICENSE) |
| Earlier origin of `agent-architecture-audit`, declared by ECC as `oh-my-agent-check` | [Huang richao / agchk](https://pypi.org/project/agchk/1.2.6/) | [MIT, Huang richao](skills/agent-architecture-audit/ORIGIN_LICENSE) |
| `skills/diagnosing-bugs/`, including its optional HITL shell template | [Matt Pocock / mattpocock/skills](https://github.com/mattpocock/skills/tree/c55ee46073ed923f86ce59a5eb3b6d895095d1b7/skills/engineering/diagnosing-bugs) | [MIT, Matt Pocock](skills/diagnosing-bugs/LICENSE) |

## Adaptations

The architecture audit was shortened and adapted to host tools, task-specific
diagnosis, evidence boundaries and conditional local-pipeline checks. The
debugging skill preserves its upstream workflow and optional helper, with host
integration and runtime-boundary guidance added. These adaptations do not claim
ownership of the upstream workflows.

## Earlier origin record

ECC's pinned skill records `oh-my-agent-check` as its origin. The `agchk` package
identifies that skill as generated output and credits Huang richao. The earlier
origin's exact revision used by ECC is not specified, so it is not independently
reconstructed here. Its credit is retained alongside ECC's attribution.

The additional MIT notice was verified from the published `agchk` 1.2.6 source
archive, SHA-256
`f05005769ccf406396aa6dea114c3da94110eef259cade941e92ba9f0af6bba0`.
The archive was inspected for license text only; no package code was installed
or executed.

These are adaptations for the current host's tools. They do not bundle upstream
plugin runtimes, hooks or services. The optional shell template requires a
compatible Bash environment and customization before use.
