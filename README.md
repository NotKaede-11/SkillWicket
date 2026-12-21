# SkillWicket

A library of 44 Markdown skills for AI coding agents. Start with one task, from reproducing a bug to checking a responsive interface in a browser. Preview the install, choose the skills you need and roll back changes with the Python installer.

## Start with the job

| Goal | First step | Evidence to keep |
|---|---|---|
| Fix a defect | [Diagnosis](skills/diagnosing-bugs/SKILL.md) and [regression test](skills/tdd/SKILL.md) | Failing example, correction and adjacent behavior |
| Build an interface | [Studio review](skills/frontend-design/references/studio.md) and [rendered checks](skills/web-design-evidence/references/browser-checks.md) | A working journey and comparable captures |
| Review a product change | [Security checks](skills/security-review/references/product-checks.md) | Allowed and denied outcomes using synthetic inputs |
| Narrow tool access | [Optional profiles, command and file policies](skills/task-skill-router/references/profiles.md) | Explicit scope and a refused request |
| Evaluate changes | [Validation guide](docs/validation.md) | Matched observations on the same case set, including failures |

No hooks are installed. Optional checks run only when invoked. The routing fixtures exercise the scorer. They cannot predict real model quality or cost.

**Choose a task, preview the changes and verify the result.** Prefer a copyable prompt? [PromptWicket](https://github.com/NotKaede-11/PromptWicket) works independently in a normal chat.

- For people, browse the catalog below or the [design directory with 24 inspiration sources and 10 UI resources](skills/web-design-evidence/references/directory.md), [50 motion techniques](skills/motion-graphics/references/effects.md), [browser checks](skills/web-design-evidence/references/browser-checks.md) and [product security checks](skills/security-review/references/product-checks.md).
- For agents, run `python -B install.py --catalog --json` for relative paths, descriptions, packs and invocation policies. Read only the selected entry and relevant references. See [workflow limits](docs/limits.md) and [tool profiles](skills/task-skill-router/references/profiles.md).
- Updating an existing checkout? The local backup and staging directory names retain their original spelling for compatibility. No local directory rename or service installation is required.

Portable, lean skills for coding agents (Antigravity, Codex, Claude Code, and compatible hosts).

**You don't need to memorize 44 skills — or install tools you don't use.** The `skills/` folder ships **19 zero-dependency core skills** (including `tdd`, `ponytail`, and `caveman`; every description strictly `<= 200` chars) that work on any host right away. Tool-specific packs (`BrowserOS Neo`, `MCP/CLI companions`, and `Domain specialists`) live under `optional/` so you only opt into what you actually use.

---

## Quick Start (Interactive Opt-In Installer)

Run the zero-dependency Python installer from the repo root — it detects your environment, lets you opt in or out of every pack, stores timestamped backups outside your skills directory (`.skillspindle-backups/`), verifies SHA-256 checksums, validates uninstall paths, and never silently downloads external binaries or edits IDE configs:

```bash
python install.py
```

Useful flags:

```bash
python -B install.py --doctor                     # Inspect the 19 bundled core skills
python -B install.py --doctor --target ~/.codex/skills --json
python -B install.py --packs core --target ~/.codex/skills --dry-run
python -B install.py --packs core --target ~/.codex/skills --yes
python install.py --packs core,browseros-neo --target ~/.codex/skills
python install.py --list-upstream                 # See 5 heavy/fast-moving upstream packs (Impeccable, UI UX Pro Max, etc.)
python install.py --packs core --clone-upstream mattpocock-skills,impeccable --install-upstream --dry-run
python -B install.py --uninstall "path/to/install_manifest.json" --dry-run
```

**Choose the destination explicitly.** In unattended mode the default is `~/.gemini/config/skills`. With no pack selection, `--yes` picks core only. It skips identical copies and stops before overwriting differing skills. Compare changes first, then add `--replace NAME` for each approved replacement. Manual-only policies stay protected. Resolve ambiguous policies by hand.

Keep the printed recovery manifest private. Review rollback with `--dry-run` and repeat without it to restore. See [validation and recovery](docs/validation.md) for upstream revisions, interruptions and legacy backups.

The router keeps simple requests short. It loads [workflow recipes](skills/task-skill-router/references/workflows.md) for larger tasks and [recovery guidance](skills/task-skill-router/references/recovery.md) when work resumes.

Or copy any individual skill folder (`skills/<name>/` or `optional/<pack>/<name>/`) manually into `~/.gemini/config/skills/`, `.agents/skills/`, or `~/.codex/skills/`. Open a fresh chat after installing so discovery updates.

### Installing Through Your AI Agent (If You Don't Run `install.py` Yourself)

If a user asks you (their AI coding agent) to install **SkillWicket** instead of running `python install.py` interactively, **do NOT blindly copy every folder or skip the opt-in choices.** First present the full list below with what each pack is used for, ask the user which ones they want, and only install/stage what they approve:

> **Agent Setup Instructions (follow in order):**
> 1. **Ask target host** (`~/.gemini/config/skills/` for Antigravity global, `.agents/skills/` for project-local, `~/.codex/skills/` for Codex, or custom path).
> 2. **List all SkillWicket packs & their uses and ask which to include:**
>    - **`core` (19 zero-dependency skills — recommended):** `task-skill-router` (auto-routing + fast CLIs + native testing), `tdd` (test-first red-green-refactor), `ponytail` (YAGNI simplest working code), `caveman` (concise `lite`/`full` status chat), `cook` (bounded build/verify loop), `diagnosing-bugs`, `blast-radius`, `security-review`, `agent-architecture-audit`, `icm-architect` (repo/vault organization), `development-log`, `hindsight` (explicit-only session lessons), `frontend-design`, `compact-interface-design`, `web-design-evidence`, `web-design-guidelines`, `frontend-a11y`, `motion-graphics`, `logo-design`.
>    - **`browseros-neo` (12 skills — only if using BrowserOS Neo):** one-call desktop/mobile UI QA, SEO launch audit, brand token extract, batch visual refs, site health sweep, flow smoke test, signed-in inbox digest, docs changelog check, ecommerce fact-check, source evidence lookup, GitHub commit pinning, primary-source comparison.
>    - **`tool-companions` (4 skills — only for tools the user has/wants):** `api-anything` (public site HTTP/JSON APIs in `--no-share` mode), `modern-web-guidance` (Chrome HTML/CSS/JS & Baseline CLI), `codebase-memory` (AST code graph MCP), `local-memory` (Mnemosyne SQLite memory MCP).
>    - **`domain-specialists` (9 skills — pick only relevant ones):** `colab-long-training` (resumable Colab Pro GPU training), `github-actions-cloud-cron` (gated 24/7 Actions cron + phone control), `offline-sync-integrity`, `local-ai-pipelines`, `transactional-conversations`, `electron-vault-safety`, `static-site-integrity`, `windows-launchers`, `experiment-evidence`.
> 3. **List the 5 heavy/fast-moving upstream skill packs (review staged revisions before copying) and ask which to clone/install:**
>    - **`mattpocock-skills`** (`mattpocock/skills`): `grill-me`, `to-spec`, `to-tickets`, `wayfinder`, `handoff`, `triage`, `teach` (`tdd` is already in `core`).
>    - **`impeccable`** (`pbakaus/impeccable`): UI critique, polish, refinement, and `DESIGN.md` playbooks.
>    - **`ui-ux-pro-max`** (`nextlevelbuilder/ui-ux-pro-max-skill`): searchable local styles, palettes, font pairings, and UX rules catalog.
>    - **`diagram-design`** (`cathrynlavery/diagram-design`): branded single-file HTML/SVG/PNG architecture and flow diagrams.
>    - **`anthropic-docs`** (`anthropics/skills`): official `docx` and `pdf` workflows (recommend manual-only for `0` Turn-0 tokens).
> 4. **Ask about optional `PyMuPDF`** (`python -m pip install --user pymupdf`) for fast long/scanned PDF reading & offline OCR via `task-skill-router/scripts/extract_pdf.py`.
> 5. **Branch on the user's answers:**
>    - For everything the user says **yes** to: run `python install.py --packs <chosen> [--clone-upstream <chosen> --install-upstream] [--install-pymupdf] --target <path> --dry-run` first, show the preview, then run without `--dry-run` once confirmed.
>    - For everything the user says **no** to: skip it cleanly and move on without nagging.
>    - Never silently download external binaries, never silently edit IDE configs, and remind the user to open a fresh chat after install.

> **Path migration note:** BrowserOS Neo workflows (`neo-*`), tool companions (`api-anything`, `modern-web-guidance`, `codebase-memory`, `local-memory`), and domain specialists moved from `skills/` into `optional/` so core installs stay zero-dependency.

---

## Direct Commands (Optional Manual Triggers)

`task-skill-router` auto-selects skills from plain language, fast local CLIs (`uv`, `rg`, `fd`, `pnpm`, `gh`, `jq`), and native-stack testing. You can also call any skill directly with **`/skill-name`** (Antigravity / Claude Code) or **`$skill-name`** (Codex):

### Core Manual & Specialist Commands

| Command (`/` or `$`) | When to call it directly |
| --- | --- |
| `/hindsight` | **Explicit-only** — save verified process lessons after a finished session (never auto-runs) |
| `/tdd` | Build features or fix bugs test-first in vertical red -> green slices |
| `/ponytail` | Enforce YAGNI / simplest working code (`lite`, `full`, `ultra`) |
| `/caveman` | Ultra-compressed status/coding replies (`lite`, `full`, `ultra`) without losing accuracy |
| `/cook` | Bounded build -> verify -> critique -> revise loop until a clear acceptance bar is met |
| `/icm-architect` | Reorganize a messy repo, folder, or vault for AI agents, or scaffold a folder-based pipeline |
| `/diagnosing-bugs` | Evidence-first bug or performance root-cause loop before editing code |
| `/blast-radius` | Trace downstream callers and contract assumptions before a risky refactor or merge |
| `/security-review` | Audit auth, permissions, uploads, payments, sensitive data, or API trust boundaries |
| `/agent-architecture-audit` | Diagnose failures across an LLM app's prompts, memory, tool routing, or output stages |

### Optional Pack Commands (If Opted In)

| Command (`/` or `$`) | Pack | When to call it directly |
| --- | --- | --- |
| `/neo-responsive-ui-qa` | `browseros-neo` | Desktop (`1440x900`) + mobile (`390x844`) screenshots, overflow, and broken assets in 1 call |
| `/neo-public-launch-audit` | `browseros-neo` | Parallel SEO/discoverability check (`robots.txt`, sitemap, canonicals, JSON-LD, private `noindex`) |
| `/neo-site-health-sweep` | `browseros-neo` | One-call sweep for broken links, images, fonts, landmarks, and unlabeled controls |
| `/neo-brand-token-extract` | `browseros-neo` | Extract rendered fonts, palette, radii, shadows, spacing, and CSS vars from a live URL |
| `/api-anything` | `tool-companions` | Fetch structured public website data via HTTP/JSON (`--no-share`) |
| `/colab-long-training` | `domain-specialists` | Resumable multi-hour Google Colab Pro GPU training without CU waste or browser RAM bloat |
| `/github-actions-cloud-cron` | `domain-specialists` | Turn a local CLI job into a gated 24/7 GitHub Actions cron + phone 1-tap control |

---

## Skill Catalog (19 Core + 25 Optional = 44 Skills)

### Core Pack — `skills/` (19 Zero-Dependency Skills)

Works out of the box on any coding-agent host with zero extra MCP servers or apps.

<details open>
<summary><strong>View all 19 core skills</strong></summary>

| Skill | Purpose |
| --- | --- |
| [Task skill router](skills/task-skill-router/SKILL.md) | Auto-route skills by phase, fast local CLIs, native-stack testing, and public release checks |
| [Test-driven development](skills/tdd/SKILL.md) | Red -> green vertical test slices at pre-agreed public seams |
| [Ponytail](skills/ponytail/SKILL.md) | Simplest working code (YAGNI, stdlib & native APIs before adding dependencies) |
| [Caveman](skills/caveman/SKILL.md) | Ultra-compressed response mode cutting output tokens while keeping technical accuracy |
| [Cook](skills/cook/SKILL.md) | Bounded build, verify, critique, and revise loop (with `Propose-Probe-Compose` recovery) |
| [Diagnosing bugs](skills/diagnosing-bugs/SKILL.md) | Reproduce failures and verify fixes at the failing boundary |
| [Blast radius](skills/blast-radius/SKILL.md) | Trace shared-contract assumptions and downstream impact |
| [Security review](skills/security-review/SKILL.md) | Inspect auth, permission, upload, payment, and API trust boundaries |
| [Agent architecture audit](skills/agent-architecture-audit/SKILL.md) | Trace failures across an LLM application's pipeline layers |
| [ICM architect](skills/icm-architect/SKILL.md) | Structure repeating processes and messy repos/vaults for AI agents |
| [Development log](skills/development-log/SKILL.md) | Keep plans, decisions, test evidence, and handoffs in sync |
| [Hindsight](skills/hindsight/SKILL.md) | Explicitly review a session and record durable lessons |
| [Frontend design](skills/frontend-design/SKILL.md) | Distinctive visual direction grounded in subject and audience |
| [Compact interface design](skills/compact-interface-design/SKILL.md) | High-density operational dashboards, tables, and fast forms |
| [Web design evidence](skills/web-design-evidence/SKILL.md) | Visual references, rendered brand tokens, and live UI QA (host-browser agnostic) |
| [Web interface guidelines](skills/web-design-guidelines/SKILL.md) | Review frontend code against published UX and accessibility checks |
| [Frontend accessibility](skills/frontend-a11y/SKILL.md) | Semantic HTML, ARIA, keyboard navigation, and focus in React/Next.js |
| [Motion graphics](skills/motion-graphics/SKILL.md) | Motion, interactive 3D, game effects, and code-rendered launch films |
| [Logo design](skills/logo-design/SKILL.md) | Original logos, wordmarks, monograms, and small-size asset checks |

</details>

### Optional Packs — `optional/` (Opt In Only If Needed)

<details>
<summary><strong>optional/browseros-neo/ — 12 BrowserOS Neo Workflows</strong> (see <a href="optional/browseros-neo/README.md">pack guide</a>)</summary>

| Skill | Purpose |
| --- | --- |
| [Neo Responsive UI QA](optional/browseros-neo/neo-responsive-ui-qa/SKILL.md) | Desktop + mobile screenshots, overflow, broken assets, and interactive refs |
| [Neo Public Launch Audit](optional/browseros-neo/neo-public-launch-audit/SKILL.md) | Parallel SEO/discoverability check across robots, sitemap, canonicals, JSON-LD |
| [Neo Brand Token Extract](optional/browseros-neo/neo-brand-token-extract/SKILL.md) | Extract rendered fonts, type scale, colors, radii, shadows, and CSS vars |
| [Neo Reference Batch Capture](optional/browseros-neo/neo-reference-batch-capture/SKILL.md) | Capture 2-5 visual reference sites in parallel with layout/type notes |
| [Neo Site Health Sweep](optional/browseros-neo/neo-site-health-sweep/SKILL.md) | Broken links, broken images/fonts, missing landmarks, and unlabeled controls |
| [Neo Flow Smoke Test](optional/browseros-neo/neo-flow-smoke-test/SKILL.md) | Multi-step interactive form/UI flow check with `waitForText` and settled diff |
| [Neo Authenticated Inbox Digest](optional/browseros-neo/neo-authenticated-inbox-digest/SKILL.md) | Read-only triage of unread/pending items in a signed-in dashboard or inbox |
| [Neo Docs Changelog Check](optional/browseros-neo/neo-docs-changelog-check/SKILL.md) | Parallel version, breaking-change, and deprecation check across 2-4 docs |
| [Neo Ecommerce Fact Check](optional/browseros-neo/neo-ecommerce-fact-check/SKILL.md) | Verify visible product price, stock, and variants against JSON-LD schema |
| [Neo Source Evidence Lookup](optional/browseros-neo/neo-source-evidence-lookup/SKILL.md) | Find a literal phrase on a primary source with resolved URL and excerpts |
| [Neo GitHub Revision Files](optional/browseros-neo/neo-github-revision-files/SKILL.md) | Pin a GitHub tag or branch to a full 40-char commit hash and blob URLs |
| [Neo Primary Source Comparison](optional/browseros-neo/neo-primary-source-comparison/SKILL.md) | Compare claims across 2-5 primary URLs in parallel preserving dates/conflicts |

</details>

<details>
<summary><strong>optional/tool-companions/ — 4 MCP & CLI-Backed Skills</strong></summary>

| Skill | Companion tool | Purpose |
| --- | --- | --- |
| [API anything](optional/tool-companions/api-anything/SKILL.md) | [API Anything](https://github.com/goodnight000/api-anything) `v0.7.0` (`--no-share`) | Direct HTTP/JSON public site data lookups without a browser |
| [Modern web guidance](optional/tool-companions/modern-web-guidance/SKILL.md) | [Modern Web Guidance](https://github.com/GoogleChrome/modern-web-guidance) `v1.0.5` | Official Chrome HTML/CSS/JS and Baseline browser support CLI |
| [Codebase memory](optional/tool-companions/codebase-memory/SKILL.md) | Codebase Memory MCP | AST graph discovery, call tracing, and impact analysis with source fallback |
| [Local memory](optional/tool-companions/local-memory/SKILL.md) | Mnemosyne (local SQLite) | Scoped cross-session preferences and confirmed project decisions |

</details>

<details>
<summary><strong>optional/domain-specialists/ — 9 Stack & Cloud Specialists</strong></summary>

| Skill | Purpose |
| --- | --- |
| [Colab long training](optional/domain-specialists/colab-long-training/SKILL.md) | Multi-hour resumable Google Colab Pro GPU training (`A100`/`G4`/`L4`) with Drive checkpoints |
| [GitHub Actions cloud cron](optional/domain-specialists/github-actions-cloud-cron/SKILL.md) | Turn a local CLI job into a gated 24/7 GitHub Actions runner + phone remote control |
| [Offline sync integrity](optional/domain-specialists/offline-sync-integrity/SKILL.md) | Durable offline mutation queues, replay-safe sync, and calendar grouping |
| [Local AI pipelines](optional/domain-specialists/local-ai-pipelines/SKILL.md) | Structured local LLM generation with runtime schemas and bounded repair |
| [Transactional conversations](optional/domain-specialists/transactional-conversations/SKILL.md) | Explicit state transitions, confirmation guards, and dispatch safety |
| [Electron vault safety](optional/domain-specialists/electron-vault-safety/SKILL.md) | IPC filesystem containment, atomic renames, and recoverable deletion |
| [Static site integrity](optional/domain-specialists/static-site-integrity/SKILL.md) | Asset hashing, generated content, and preview vs. production metadata |
| [Windows launchers](optional/domain-specialists/windows-launchers/SKILL.md) | Reliable Windows setup/launch scripts, UTF-8 encoding, and port ownership |
| [Experiment evidence](optional/domain-specialists/experiment-evidence/SKILL.md) | Frozen comparison manifests, reproducible tests, and result verification |

</details>

---

## Recommended Upstream Skill Packs (Opt In via `install.py`)

First use clones the requested upstream repositories. Later runs reuse the staged checkout. Review its commit before installing. Run `python install.py` for the interactive walkthrough or `python install.py --list-upstream` to list the packs.

| Pack key | Upstream repo | What it adds |
| --- | --- | --- |
| `mattpocock-skills` | [mattpocock/skills](https://github.com/mattpocock/skills) | `grill-me`, `to-spec`, `to-tickets`, `wayfinder`, `handoff`, `triage`, `teach` (`tdd` is already in core) |
| `impeccable` | [pbakaus/impeccable](https://github.com/pbakaus/impeccable) | Focused UI refinement, critique, polish, and `DESIGN.md` workflows |
| `ui-ux-pro-max` | [nextlevelbuilder/ui-ux-pro-max-skill](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill) | Local searchable catalog of styles, palettes, font pairings, and UX rules |
| `diagram-design` | [cathrynlavery/diagram-design](https://github.com/cathrynlavery/diagram-design) | Branded single-file HTML/SVG/PNG architecture, flowchart, sequence, and ER diagrams |
| `anthropic-docs` | [anthropics/skills](https://github.com/anthropics/skills) | Official `docx` & `pdf` document workflows (recommended manual-only for `0` Turn-0 tokens) |

---

## Optional Companion Setup Notes

- **Fast long/scanned PDF reading:** `task-skill-router/scripts/extract_pdf.py` uses optional [PyMuPDF](https://pymupdf.readthedocs.io/) (`python -m pip install --user pymupdf`) with automatic Windows built-in OCR or optional `rapidocr-onnxruntime`.
- **BrowserOS Neo:** See [browser-readiness.md](skills/task-skill-router/references/browser-readiness.md) and [optional/browseros-neo/README.md](optional/browseros-neo/README.md).
- **Other optional tools:** [Chrome DevTools MCP](https://github.com/ChromeDevTools/chrome-devtools-mcp) (`--headless --isolated`), [OpenUI](https://github.com/thesysdev/openui) (project-level generative UI stack), and [design/motion source guide](skills/task-skill-router/references/november-2026-sources.md).

---

## Validation, Docs & License

Run `python -B scripts/validate.py` to validate all 44 skills across `skills/` and `optional/` — checking `<= 200c` description budgets and estimated initial description tokens, invocation policies, inline `scripts/` references, local Markdown links, README coverage, and privacy patterns ([validation scope](docs/validation.md)).

- [Design notes](docs/design-notes.md) · [Skill structure](docs/skill-updates.md) · [Contributing](CONTRIBUTING.md) · [Third-party notices](THIRD_PARTY_NOTICES.md)
- Newly authored material is [MIT licensed](LICENSE); included adaptations retain their upstream notices in [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md).
