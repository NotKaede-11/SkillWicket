# Routing examples

Match these examples against the current host catalog and the requested phase.
When a named skill is unavailable, use the available capability and report any material gap.

| Task | Lead and complementary routes |
| --- | --- |
| New UI or visual redesign | `frontend-design` leads. Add `web-design-evidence` for reference work or rendered verification. Consult platform guidance for an actual compatibility decision. |
| Streaming charts, forms or tables in chat | Check the existing renderer, schema validation, fallback and keyboard behavior first. Evaluate an optional renderer only if needed. No package install is implied. |
| Operational dashboard, editor or form | `compact-interface-design` for density and primary actions, `frontend-a11y` for interactive React or Next.js behavior |
| UI implementation review | `web-design-guidelines` for source findings and `neo-responsive-ui-qa` / `neo-site-health-sweep` for rendered desktop and mobile checks |
| Several build rounds with an explicit acceptance bar | `cook` coordinates the loop with the task's design, implementation and verification skills |
| Original mark or purposeful 3D, motion or launch film | `logo-design` or `motion-graphics` according to the deliverable |
| Style, typography, palette, chart or stack alternatives | `ui-ux-pro-max` when its local design catalog is installed |
| Public website release | [Discoverability check](public-discoverability.md) + `neo-public-launch-audit` (and `neo-ecommerce-fact-check` for product pages) on intended public routes |
| Fast structured public website data or turning a public site into an API | `api-anything` (`--no-share` MCP/CLI); keep interactive browsing, signed-in work, live UI QA and saved evidence in BrowserOS Neo |
| Browser QA, brand/reference capture, signed-in triage, flow tests or source evidence | Matching `neo-*` skill (`neo-responsive-ui-qa`, `neo-public-launch-audit`, `neo-brand-token-extract`, `neo-reference-batch-capture`, `neo-site-health-sweep`, `neo-flow-smoke-test`, `neo-authenticated-inbox-digest`, `neo-docs-changelog-check`, `neo-ecommerce-fact-check`, `neo-source-evidence-lookup`, `neo-github-revision-files`, `neo-primary-source-comparison`); see [BrowserOS workflows](browseros-workflows.md) |
| Organize or restructure a messy folder, repo or vault for AI agents | `icm-architect` (propose migration map before moving; keep `codebase-memory` for source symbol queries and `blast-radius` for diff contract impact) |
| Repository structure or shared contract | Prefer `codebase-memory` for symbols and callers. Check index freshness and coverage, then read source for gaps. Use direct source discovery if unavailable and `blast-radius` for contract impact. |
| Visual knowledge map across code, documents and images | Use Graphify only on explicit request if available. Keep outputs within the authorized workspace. Skip graph generation for ordinary code lookup. |
| Workflow selection and planning interviews | Route routine tasks directly. Keep optional interview helpers explicit. Before retiring a helper, check who references its instructions, including manual skills. |
| Hard bug or failing agent pipeline | `diagnosing-bugs` for reproduction, `agent-architecture-audit` when routing, retrieval or output stages are at issue |
| Test-first feature or bug fix / integration tests | `tdd` (red -> green vertical slices at pre-agreed seams) |
| Coding simplification & terse status chat | `ponytail` (YAGNI / stdlib-first, never dropping features or tests) and `caveman` (`lite` default; never compress docs/artifacts or uncertainty) |
| Authentication, authorization or sensitive boundaries | `security-review` complements standards and spec review |
| Project handoff and experiment decisions | `development-log` with the active project's existing records |
| Durable preferences and confirmed decisions | `local-memory` when the scoped Mnemosyne text-search backend is connected |
| Requested project lessons | Explicit `hindsight` using the project's lessons convention |
| Word, PDF or another structured artifact | Select the host's format-specific workflow and verify the rendered result as applicable |
| Read or search long (15+ pages) or scanned PDFs | `python -B <router-dir>/scripts/extract_pdf.py <file> --info / --search / --pages ... --ocr auto` (`pymupdf` + Windows built-in OCR or optional `rapidocr-onnxruntime`); use native file inspection for short/visual PDFs |
| Multi-hour resumable Google Colab Pro GPU training | Optional `colab-long-training` (CPU pre-staging, normal user tab, `\r` log filtering, `timeout=None`, `nvidia-smi` verify) |
| Turn a local CLI job into a `$0/mo` 24/7 GitHub Actions cron + remote control | Optional `github-actions-cloud-cron` (zero-secret push + `gh secret set`, gated `vars.AUTO_RESTART_ENABLED` cron) |

## Fast local CLIs (prefer when installed; always respect project lockfiles)

| Operation | Prefer | Over |
| --- | --- | --- |
| Python packages, venvs, ephemeral runs | `uv` (`uv pip`, `uv venv`, `uv run`) | `pip` / `python -m venv` (keep existing Poetry/uv/pip lockfiles intact) |
| Recursive text / code search | `rg` | `grep -r` / `Select-String` |
| Recursive file discovery | `fd` | `find` / `Get-ChildItem -Recurse` |
| Node installs (no conflicting lockfile) | `pnpm` | `npm` (keep `npm` if `package-lock.json` is committed) |
| GitHub issues, PRs, releases, API | `gh` | Browser scraping or manual `curl` |
| JSON filtering / shaping in shell | `jq` | Ad-hoc Python one-liners |

## Native-stack verification & fast static gates (avoid throwaway Python scratch scripts)

Run a fast native static/syntax gate first (catches typos/type errors in <2s, never replaces functional tests), then verify in the target stack's native runner:

| Stack / target | Fast static gate -> native verifier | Guardrail |
| --- | --- | --- |
| JS / TS / React / Next.js | `tsc --noEmit` -> repo's runner (`vitest run --changed --silent=passed-only` / `jest` / `playwright test --only-changed` / `--last-failed`) or `node --test --test-rerun-failures=<tmp>` + BrowserOS Neo QA | Match the repo's runner & version flags; keep rerun state files in a temp/gitignored path; `0` tests != pass; browser QA only for layout/interaction changes |
| C / C++ / Rust binaries | `cargo check` / compiler build -> native binary checks (`ctest`, `cargo test`, domain bench/smoke runners) | Keep Python for high-level data/stats analysis, plotting, and batch orchestration |
| HTML / CSS / UI / Sites | Markup/lint check -> live browser QA with an available host or optional Neo flows (`neo-responsive-ui-qa`, `neo-site-health-sweep`, `neo-flow-smoke-test`) | Use representative sizes. Skip browser startup for a text typo |
| Standalone JS / shell / SQLite / configs | Native parser/runtime (`node --test`, PowerShell `Parser::ParseFile`, `sqlite3`, `jq`, `rg`, `git diff`) | Use native tools for quick checks; keep real Python validators for complex multi-file schema/hash invariants |
| Python repos & existing harnesses | `python -B -m py_compile` -> `pytest --lf -q --tb=short` / `--ff` / `unittest` (`-x -q` while iterating) | `0` tests != pass; always run the full affected suite unfiltered once before finishing and filter large outputs with checked vs. omitted counts |

Use each installed skill's current invocation policy. For example, offer an
explicit handoff, implementation, triage or lessons workflow when its manual-only
setting applies. Follow the task's authorization for any resulting operations.

## Resolve overlapping tasks

| Request | First action | Stop or switch |
|---|---|---|
| Find the cause of a failed checkout | Reproduce on a fixture and inspect the first divergent state. | Report evidence for diagnosis only. Switch to regression testing when a fix is requested. |
| Improve an existing form | Keep the design system. Trace one submission, validation and recovery. | Bring in accessibility guidance for interaction issues. Escalate to visual direction only when the brief changes the design. |
| Review a screenshot | Identify visible hierarchy and readability issues. | Leave keyboard, focus and runtime claims pending until verified in a browser. |
| Resume after an interrupted run | Read the current artifact and job state before scheduling anything. | Continue independent work while an uncertain external write is reconciled. |
| Explain a manual skill by name | Describe it from metadata or the requested reference. | Do not invoke it, edit settings or start a workflow. |
