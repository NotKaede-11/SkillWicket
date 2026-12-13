# Skillspindle

Portable, lean skills for coding agents (Antigravity, Codex, and compatible hosts).

**You don't need to memorize 39 skills.** Install [`task-skill-router`](skills/task-skill-router/SKILL.md) alongside the skills you want, describe your task in plain language, and the agent automatically selects the right skills by phase, stack, and fast native tooling.

---

## Quick Start

Copy the **whole skill folder** (`skills/<name>/`, including its `references/`, `scripts/`, and `LICENSE` when present) into your agent's skills directory:

- **Antigravity:** `~/.gemini/config/skills/<name>/` (global) or `.agents/skills/<name>/` (per-project)
- **Codex:** `~/.codex/skills/<name>/`
- **Other agents:** Copy into your host's configured skills root

> Back up any existing skill before replacing it, and open a fresh chat so your host refreshes discovery. Install only the skills relevant to your work.

---

## Direct Commands (Optional Manual Triggers)

Most skills auto-trigger through `task-skill-router`, but you can invoke any skill directly whenever you want a specific workflow immediately — use **`/skill-name`** (Antigravity / Claude Code), **`$skill-name`** (Codex), or just name it in plain English.

### High-Value Manual & Specialist Commands

| Command (`/` or `$`) | When to call it directly |
| --- | --- |
| `/hindsight` | **Explicit-only** — save verified process lessons after a finished session (never auto-runs) |
| `/cook` | Run a bounded build -> verify -> critique -> revise loop until a clear acceptance bar is met |
| `/icm-architect` | Reorganize a messy repo, folder, or vault for AI agents, or scaffold a folder-based agent pipeline |
| `/diagnosing-bugs` | Force an evidence-first bug or performance root-cause loop before editing code |
| `/blast-radius` | Trace downstream callers and contract assumptions before a risky refactor or merge |
| `/security-review` | Audit auth, permissions, uploads, payments, sensitive data, or API trust boundaries |
| `/agent-architecture-audit` | Diagnose failures across an LLM app's prompts, memory, tool routing, or output stages |

### Direct Browser, QA & Public Data Commands

| Command (`/` or `$`) | When to call it directly |
| --- | --- |
| `/neo-responsive-ui-qa` | Desktop (`1440x900`) + mobile (`390x844`) screenshots, overflow, and broken-asset QA in 1 call |
| `/neo-public-launch-audit` | Parallel SEO & discoverability check (`robots.txt`, sitemap, canonicals, JSON-LD, private `noindex`) |
| `/neo-site-health-sweep` | One-call sweep for broken links, images, fonts, landmarks, and unlabeled controls |
| `/neo-brand-token-extract` | Extract rendered fonts, palette, radii, shadows, spacing, and CSS variables from a live URL |
| `/api-anything` | Fetch structured public website data via HTTP/JSON or turn a public site into an API (`--no-share`) |

---

## Full Skill Catalog (39 Skills)

The router handles these automatically — expand any section to inspect or pick individual folders.

<details>
<summary><strong>Core Routing, Engineering & Memory (11 skills)</strong></summary>

| Skill | Purpose |
| --- | --- |
| [Task skill router](skills/task-skill-router/SKILL.md) | Auto-route skills by phase, fast local CLIs, native-stack testing, and public release checks |
| [Cook](skills/cook/SKILL.md) | Bounded build, verify, critique, and revise loop (with `Propose-Probe-Compose` recovery) |
| [Diagnosing bugs](skills/diagnosing-bugs/SKILL.md) | Reproduce failures and verify fixes at the failing boundary |
| [Blast radius](skills/blast-radius/SKILL.md) | Trace shared-contract assumptions and downstream impact |
| [Security review](skills/security-review/SKILL.md) | Inspect auth, permission, upload, payment, and API trust boundaries |
| [Codebase memory](skills/codebase-memory/SKILL.md) | AST graph discovery, call tracing, and impact analysis with source fallback |
| [Agent architecture audit](skills/agent-architecture-audit/SKILL.md) | Trace failures across an LLM application's pipeline layers |
| [ICM architect](skills/icm-architect/SKILL.md) | Structure repeating processes and messy repos/vaults for AI agents |
| [Development log](skills/development-log/SKILL.md) | Keep plans, decisions, test evidence, and handoffs in sync |
| [Local memory](skills/local-memory/SKILL.md) | Scoped cross-session preferences and project decisions via local text search |
| [Hindsight](skills/hindsight/SKILL.md) | Explicitly review a session and record durable lessons |

</details>

<details>
<summary><strong>Design, Frontend & Web Platform (8 skills)</strong></summary>

| Skill | Purpose |
| --- | --- |
| [Frontend design](skills/frontend-design/SKILL.md) | Distinctive visual direction grounded in subject and audience |
| [Compact interface design](skills/compact-interface-design/SKILL.md) | High-density operational dashboards, tables, and fast forms |
| [Modern web guidance](skills/modern-web-guidance/SKILL.md) | Official Chrome HTML/CSS/JS and Baseline browser support guides |
| [Web design evidence](skills/web-design-evidence/SKILL.md) | Visual references, rendered brand tokens, and live UI QA |
| [Web interface guidelines](skills/web-design-guidelines/SKILL.md) | Review frontend code against published UX and accessibility checks |
| [Frontend accessibility](skills/frontend-a11y/SKILL.md) | Semantic HTML, ARIA, keyboard navigation, and focus in React/Next.js |
| [Motion graphics](skills/motion-graphics/SKILL.md) | Motion, interactive 3D, game effects, and code-rendered launch films |
| [Logo design](skills/logo-design/SKILL.md) | Original logos, wordmarks, monograms, and small-size asset checks |

</details>

<details>
<summary><strong>BrowserOS Neo & Public Data Workflows (13 skills)</strong></summary>

Each `neo-*` workflow runs in one bounded BrowserOS Neo `run` call with `Promise.all` parallelism and automatic tab cleanup.

| Skill | Purpose |
| --- | --- |
| [API anything](skills/api-anything/SKILL.md) | Direct HTTP/JSON public site data lookups (`--no-share`); no browser needed |
| [Neo Responsive UI QA](skills/neo-responsive-ui-qa/SKILL.md) | Desktop + mobile screenshots, overflow, broken assets, and interactive refs |
| [Neo Public Launch Audit](skills/neo-public-launch-audit/SKILL.md) | Parallel SEO/discoverability check across robots, sitemap, canonicals, JSON-LD |
| [Neo Brand Token Extract](skills/neo-brand-token-extract/SKILL.md) | Extract rendered fonts, type scale, colors, radii, shadows, and CSS vars |
| [Neo Reference Batch Capture](skills/neo-reference-batch-capture/SKILL.md) | Capture 2-5 visual reference sites in parallel with layout/type notes |
| [Neo Site Health Sweep](skills/neo-site-health-sweep/SKILL.md) | Broken links, broken images/fonts, missing landmarks, and unlabeled controls |
| [Neo Flow Smoke Test](skills/neo-flow-smoke-test/SKILL.md) | Multi-step interactive form/UI flow check with `waitForText` and settled diff |
| [Neo Authenticated Inbox Digest](skills/neo-authenticated-inbox-digest/SKILL.md) | Read-only triage of unread/pending items in a signed-in dashboard or inbox |
| [Neo Docs Changelog Check](skills/neo-docs-changelog-check/SKILL.md) | Parallel version, breaking-change, and deprecation check across 2-4 docs |
| [Neo Ecommerce Fact Check](skills/neo-ecommerce-fact-check/SKILL.md) | Verify visible product price, stock, and variants against JSON-LD schema |
| [Neo Source Evidence Lookup](skills/neo-source-evidence-lookup/SKILL.md) | Find a literal phrase on a primary source with resolved URL and excerpts |
| [Neo GitHub Revision Files](skills/neo-github-revision-files/SKILL.md) | Pin a GitHub tag or branch to a full 40-char commit hash and blob URLs |
| [Neo Primary Source Comparison](skills/neo-primary-source-comparison/SKILL.md) | Compare claims across 2-5 primary URLs in parallel preserving dates/conflicts |

</details>

<details>
<summary><strong>Domain Specialists (7 skills — install only if relevant)</strong></summary>

| Skill | Purpose |
| --- | --- |
| [Offline sync integrity](skills/offline-sync-integrity/SKILL.md) | Durable offline mutation queues, replay-safe sync, and calendar grouping |
| [Local AI pipelines](skills/local-ai-pipelines/SKILL.md) | Structured local LLM generation with runtime schemas and bounded repair |
| [Transactional conversations](skills/transactional-conversations/SKILL.md) | Explicit state transitions, confirmation guards, and dispatch safety |
| [Electron vault safety](skills/electron-vault-safety/SKILL.md) | IPC filesystem containment, atomic renames, and recoverable deletion |
| [Static site integrity](skills/static-site-integrity/SKILL.md) | Asset hashing, generated content, and preview vs. production metadata |
| [Windows launchers](skills/windows-launchers/SKILL.md) | Reliable Windows setup/launch scripts, UTF-8 encoding, and port ownership |
| [Experiment evidence](skills/experiment-evidence/SKILL.md) | Frozen comparison manifests, reproducible tests, and result verification |

</details>

---

## Optional Companion Tools

Every skill degrades cleanly without extra tools, so install only what you actually use:

<details>
<summary><strong>View optional MCP servers & CLIs (BrowserOS Neo, Chrome DevTools, API Anything, PyMuPDF, etc.)</strong></summary>

| Tool | Unlocks | Privacy / setup note |
| --- | --- | --- |
| **BrowserOS Neo** | All `neo-*` workflows, signed-in flows, live desktop/mobile UI QA | See [browser-readiness.md](skills/task-skill-router/references/browser-readiness.md) for startup and 4-step reconnect recovery |
| **[Chrome DevTools MCP](https://github.com/ChromeDevTools/chrome-devtools-mcp)** | Headless console, network waterfall, and performance/CLS traces | Pin with `--headless --isolated` |
| **[API Anything](https://github.com/goodnight000/api-anything)** (`v0.7.0`) | Direct public site HTTP/JSON lookups without a browser | Node >= 22.13; use `--no-share` (or `--no-share --local-only`) |
| **[Modern Web Guidance](https://github.com/GoogleChrome/modern-web-guidance)** (`v1.0.4`) | Official Chrome web platform & Baseline docs CLI | Node >= 22; invoked on demand via `npx -y modern-web-guidance@1.0.4` |
| **Codebase Memory MCP** | AST codebase knowledge graph (`codebase-memory`) | Always check coverage and fall back to source reads on gaps |
| **Mnemosyne (local SQLite)** | Scoped cross-session preferences & project memory (`local-memory`) | Local-only; separate `preferences` vs. project banks |
| **[PyMuPDF](https://pymupdf.readthedocs.io/)** | Fast local PDF reading/search/OCR (`task-skill-router/scripts/extract_pdf.py`) | `pip install --user pymupdf`; auto-uses Windows built-in OCR or optional `rapidocr-onnxruntime` |
| **[OpenUI](https://github.com/thesysdev/openui)** | Streaming generative UI in AI chat/copilot apps you build | Project dependency (`@openuidev/cli`), not a global skill |
| **[Impeccable](https://github.com/pbakaus/impeccable)** & **[UI UX Pro Max](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill)** | Optional UI refinement & design-option catalogs | See [source guide](skills/task-skill-router/references/november-2026-sources.md) |

</details>

---

## Validation, Docs & License

Run `python -B scripts/validate.py` to check skill metadata, local links, and privacy patterns ([validation scope](docs/validation.md)).

- [Design notes](docs/design-notes.md) · [Skill structure](docs/skill-updates.md) · [Contributing](CONTRIBUTING.md) · [Third-party notices](THIRD_PARTY_NOTICES.md)
- Newly authored material is [MIT licensed](LICENSE); included adaptations retain their upstream notices in [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md).
