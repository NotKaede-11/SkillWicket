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
| [Modern web guidance](skills/modern-web-guidance/SKILL.md) | Search official Google Chrome HTML/CSS/JS and Baseline support guides |
| [ICM architect](skills/icm-architect/SKILL.md) | Structure repeating processes and messy repos or vaults for AI agents |
| [API anything](skills/api-anything/SKILL.md) | Fetch structured public website data via HTTP/JSON or turn sites into APIs |
| [Security review](skills/security-review/SKILL.md) | Inspect application trust and permission boundaries |
| [Blast radius](skills/blast-radius/SKILL.md) | Test assumptions about shared contracts and downstream behavior |
| [Codebase memory](skills/codebase-memory/SKILL.md) | Trace code structure using graph coverage and source evidence |
| [Local memory](skills/local-memory/SKILL.md) | Recall durable preferences and decisions through optional local text search |
| [Hindsight](skills/hindsight/SKILL.md) | Explicitly review and record durable project lessons |
| [Neo Responsive UI QA](skills/neo-responsive-ui-qa/SKILL.md) | Desktop and mobile UI QA screenshots, overflow, assets and interactive refs |
| [Neo Public Launch Audit](skills/neo-public-launch-audit/SKILL.md) | Parallel SEO and discoverability audit across robots, sitemap, canonicals and JSON-LD |
| [Neo Brand Token Extract](skills/neo-brand-token-extract/SKILL.md) | Extract rendered fonts, palette, radii, shadows, spacing and CSS variables |
| [Neo Reference Batch Capture](skills/neo-reference-batch-capture/SKILL.md) | Capture 2-5 visual reference sites in parallel with layout and typography notes |
| [Neo Site Health Sweep](skills/neo-site-health-sweep/SKILL.md) | Sweep a preview or live site for broken links, images, landmarks and labels |
| [Neo Flow Smoke Test](skills/neo-flow-smoke-test/SKILL.md) | Multi-step interactive form or UI flow test using refs, waitForText and diff |
| [Neo Authenticated Inbox Digest](skills/neo-authenticated-inbox-digest/SKILL.md) | Read-only triage of unread or pending items in a signed-in dashboard or inbox |
| [Neo Docs Changelog Check](skills/neo-docs-changelog-check/SKILL.md) | Parallel version, breaking-change and deprecation check across 2-4 official docs |
| [Neo Ecommerce Fact Check](skills/neo-ecommerce-fact-check/SKILL.md) | Verify rendered product price, stock and variants against JSON-LD structured data |
| [Neo Source Evidence Lookup](skills/neo-source-evidence-lookup/SKILL.md) | Find a literal phrase on a primary source with nearby excerpts |
| [Neo GitHub Revision Files](skills/neo-github-revision-files/SKILL.md) | Pin a GitHub tag or branch to a full commit hash and blob URLs |
| [Neo Primary Source Comparison](skills/neo-primary-source-comparison/SKILL.md) | Compare claims across 2-5 primary sources in parallel with dates and versions |

Browser workflows require connected BrowserOS Neo tools (via `run` and
`mark_skill_run`). Each `neo-*` skill runs in a single bounded `run` call with
`Promise.all` parallelism where helpful and automatic cleanup of temporary tabs.

## Use

Browse the table above and select a skill for your task. Each folder contains
its workflow and local references. Tool-specific workflows use the relevant
host connection when available.

Copy the selected **whole skill folder**, including its references, metadata,
scripts and license when present, into your agent's skills directory:

- **Codex:** `~/.codex/skills/<name>/` (invoke explicitly with `$skill-name` or let the host match from descriptions)
- **Antigravity:** `~/.gemini/config/skills/<name>/` for global use, or `.agents/skills/<name>/` inside a project (ask naturally in plain language or by skill name)
- **Other agents:** Copy the folder into your host's configured skills root

Back up an existing skill before replacing it. A fresh chat or host reload may be needed for discovery to update. Invoke manual-only skills such as `$hindsight` explicitly. Install only the skills relevant to your workflow.

## Optional companion tools & MCP setup

All skills degrade gracefully when an optional tool is absent, but connecting the matching companion tools unlocks live browser QA, code graphs, public site APIs, and local memory:

| Tool | Used by | Why install (optional) | Notes & privacy posture |
| --- | --- | --- | --- |
| **BrowserOS Neo** | `task-skill-router`, `web-design-evidence`, `neo-*` | Dedicated persistent browser MCP for live desktop/mobile UI QA, signed-in flows, and saved evidence workflows | Default browser for interactive/signed-in work; see [browser-readiness.md](skills/task-skill-router/references/browser-readiness.md) for startup and 4-step reconnect recovery |
| **[Chrome DevTools MCP](https://github.com/ChromeDevTools/chrome-devtools-mcp)** | `web-design-evidence`, `task-skill-router` | Isolated headless console, network waterfall, and performance/CLS traces | Run pinned with `--headless --isolated` and telemetry/eval disabled |
| **[API Anything](https://github.com/goodnight000/api-anything)** (`v0.7.0`) | `api-anything`, `task-skill-router` | Fast structured public website data lookups and site-to-API operations over plain HTTP | Requires Node >= 22.13; use `--no-share` (query public catalog, never upload learned ops) or `--no-share --local-only`; keep signed-in work in Neo |
| **[Modern Web Guidance](https://github.com/GoogleChrome/modern-web-guidance)** (`v1.0.4`) | `modern-web-guidance`, `web-design-evidence` | Official Google Chrome CLI guides for modern HTML, CSS, JS, and Baseline browser support | Requires Node >= 22; invoked on demand via pinned `npx -y modern-web-guidance@1.0.4` |
| **Codebase Memory MCP** | `codebase-memory`, `task-skill-router` | AST codebase knowledge graph for architecture, callers, and impact tracing | Always check index coverage and fall back to source reads on partial/unindexed files |
| **Mnemosyne (local SQLite)** | `local-memory` | Scoped cross-session preferences and confirmed project decisions | Keep local-only; separate user preferences from per-project banks; no transcript dumps |
| **[OpenUI](https://github.com/thesysdev/openui)** | `task-skill-router` *(project stack)* | Streaming generative UI components (charts, forms, tables) for AI chat/copilot web apps you build | Project dependency (`@openuidev/cli`), not installed as a global skill |
| **[PyMuPDF](https://pymupdf.readthedocs.io/)** *(optional `extract_pdf.py`)* | `task-skill-router` (`scripts/extract_pdf.py`) | Instant text extraction, `--search`, and `--pages` slicing on long (15+ page) or scanned PDFs | `python -m pip install --user pymupdf`; automatically falls back to Windows built-in offline OCR (`Windows.Media.Ocr`) or optional `rapidocr-onnxruntime` on scanned pages |
| **[Impeccable](https://github.com/pbakaus/impeccable)** & **[UI UX Pro Max](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill)** | `task-skill-router`, `frontend-design` | Focused UI refinement playbooks and searchable local palette/type/chart catalog | See [source guide](skills/task-skill-router/references/november-2026-sources.md) |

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
