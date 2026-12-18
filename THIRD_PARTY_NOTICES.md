# Third-party notices

Skillspindle's root MIT license covers newly authored material. The components
listed below retain their own upstream copyright notices and license terms.

| Component | Upstream attribution | License |
| --- | --- | --- |
| `skills/agent-architecture-audit/` | [Affaan Mustafa / affaan-m/ECC](https://github.com/affaan-m/ECC/blob/8321021c54d670126ce3b2969d5deb880b4b0c2a/skills/agent-architecture-audit/SKILL.md) | [MIT, Affaan Mustafa](skills/agent-architecture-audit/LICENSE) |
| Earlier origin of `agent-architecture-audit`, declared by ECC as `oh-my-agent-check` | [Huang richao / agchk](https://pypi.org/project/agchk/1.2.6/) | [MIT, Huang richao](skills/agent-architecture-audit/ORIGIN_LICENSE) |
| `skills/diagnosing-bugs/`, including its optional HITL shell template | [Matt Pocock / mattpocock/skills](https://github.com/mattpocock/skills/tree/c55ee46073ed923f86ce59a5eb3b6d895095d1b7/skills/engineering/diagnosing-bugs) | [MIT, Matt Pocock](skills/diagnosing-bugs/LICENSE) |
| `skills/tdd/` (`SKILL.md`, `tests.md`, `mocking.md`) | [Matt Pocock / mattpocock/skills](https://github.com/mattpocock/skills) | [MIT, Matt Pocock](skills/tdd/LICENSE) |
| `skills/ponytail/` | [Dietrich Gebert / DietrichGebert/ponytail](https://github.com/DietrichGebert/ponytail) | [MIT, Dietrich Gebert](skills/ponytail/LICENSE) |
| `skills/caveman/` (prose skill only, no proxy binaries) | [Julius Brussee / JuliusBrussee/caveman](https://github.com/JuliusBrussee/caveman) | [MIT, Julius Brussee](skills/caveman/LICENSE) |
| `skills/cook/` | [Leon Lin / Cook](https://github.com/Leonxlnx/cook/tree/b23cac6fd9439dfddcab61b14808e7bf72549b46) | [MIT, Leon Lin](skills/cook/LICENSE) |
| `skills/logo-design/` | [kaankiziltug / Logo Design Skill](https://github.com/kaankiziltug/logo-design-skill/tree/e9eaddc07895575253d6663320354a708f53e955) | [MIT, kaankiziltug](skills/logo-design/LICENSE) |
| `skills/frontend-design/` | [Anthropic / frontend-design](https://github.com/anthropics/skills/tree/33375500bcea98d610eb30ce10ac4e59b89c390d/skills/frontend-design) | [Apache-2.0](skills/frontend-design/LICENSE.txt) |
| `skills/frontend-a11y/` | [ECC / Frontend Accessibility Patterns](https://github.com/affaan-m/ECC/tree/8321021c54d670126ce3b2969d5deb880b4b0c2a/skills/frontend-a11y) | [MIT, Affaan Mustafa](skills/frontend-a11y/LICENSE) |
| `skills/web-design-guidelines/` and its pinned checklist | [Vercel Labs / Web Interface Guidelines](https://github.com/vercel-labs/web-interface-guidelines/tree/e3d624baaf29dc1fc645aff3e38f03e564d2d6b1) | [MIT, Vercel Labs](skills/web-design-guidelines/LICENSE) |
| `skills/security-review/` | [ECC / security-review](https://github.com/affaan-m/ECC/tree/e482e579415fde18357cafce70f177ae19fd7f03/skills/security-review) | [MIT, Affaan Mustafa](skills/security-review/LICENSE) |
| `skills/blast-radius/` | Tim Harris / Click AI, revision `a9317e03733da7f54b5da0eaa8edcb2697495cf5`, with earlier credit to Lauren Tan / pstack | [MIT, Tim Harris](skills/blast-radius/LICENSE) |
| `skills/hindsight/` | [EfficientStreet / hindsight](https://github.com/EfficientStreet/hindsight/tree/d43d7282058b41d31110be47612623ab2cc3eeb5) | [MIT, SomewhereSimulated](skills/hindsight/LICENSE) |
| `skills/icm-architect/` | [Jake Van Clief / RinDig/icm-architect](https://github.com/RinDig/icm-architect/tree/8bc2f5610d3843b3ffa31a142effe6b6337fef3c) | [MIT, Jake Van Clief](skills/icm-architect/LICENSE) |
| `optional/tool-companions/modern-web-guidance/` | [Google Chrome / modern-web-guidance](https://github.com/GoogleChrome/modern-web-guidance/tree/f86bda736bdb/skills/modern-web-guidance) (`v1.0.5`) | [Apache-2.0](optional/tool-companions/modern-web-guidance/LICENSE) |
| `optional/tool-companions/api-anything/` | [Tianjun Zheng / goodnight000/api-anything](https://github.com/goodnight000/api-anything/tree/8ba5133a62624209bf3af274a8fc7304f0f2c470/skills/api-anything) (`v0.7.0`) | [MIT, Tianjun Zheng](optional/tool-companions/api-anything/LICENSE) |

## Adaptations

The architecture audit was shortened and adapted to host tools, task-specific
diagnosis, evidence boundaries and conditional local-pipeline checks. The
debugging skill preserves its upstream workflow and optional helper, with host
integration and runtime-boundary guidance added. These adaptations do not claim
ownership of the upstream workflows.

Cook, Logo Design and Blast Radius were adapted to standalone workflows.
Frontend Accessibility Patterns were condensed into implementation checks.
Web Interface Guidelines include an offline checklist with a host-neutral
entrypoint. The security review is scoped to defensive application review.
Hindsight retains explicit-only invocation and writes project lessons when
requested. ICM Architect narrows its trigger description to avoid colliding
with source-graph symbol queries and adds explicit workspace-boundary guidance.
Modern Web Guidance pins `v1.0.5` CLI lookups without bundling the full guide
tree. API Anything narrows its scope to public structured website data and
site-to-API workflows in `--no-share` mode so signed-in browser sessions and UI
QA stay in BrowserOS Neo. The design and motion references link external
material for study. Their referenced assets and tooling remain with their
respective projects.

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
