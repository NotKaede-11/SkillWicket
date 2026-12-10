---
name: icm-architect
description: Design a repeating process into an ICM folder-based agent workspace, or audit and reorganize a messy folder, repo, or vault for AI agents. Skip for code symbol queries or pure AGENTS.md docs.
license: MIT
---

# ICM Architect

Build workspaces where the folder structure does the orchestration. One agent, reading the right files at the right moment, replaces a multi-agent framework: numbered folders carry sequencing, hierarchy carries context scoping, plain markdown files carry state. A person can open any folder and see what state the system is in, because state is just files. The routing files are the catalog: small and stable, they point at the shelves where the content lives.

Method: Interpretable Context Methodology (Van Clief & McDermott, arXiv:2603.16021, MIT-licensed). It runs in any agent or model that can read files: nothing in a workspace depends on one vendor's tools.

## Host boundaries

Stay strictly inside the active workspace directory when auditing or restructuring. Use `codebase-memory` for source-code symbol, caller, or dependency queries, `blast-radius` for diff contract impact, and dedicated docs tooling when only maintaining `AGENTS.md` files without restructuring folders. Always present the proposed migration map and wait for explicit approval before moving files.

## The invariants

Every ICM starts from these ten defaults. When a task genuinely needs a different choice, break an invariant deliberately and document why in the nearest `CONTEXT.md` or `AGENTS.md`:

1. **One folder, one job.** Each folder does a single step or holds a single kind of thing, and states its purpose inside itself.
2. **A small, stable entry file.** `AGENTS.md` at the root answers "where am I, where does everything live, where do I go for task X" and nothing else (under ~60 lines; it routes and never holds content). Other agent entry filenames get a one-line pointer, never a second copy (see [references/core.md](references/core.md)).
3. **Numbering encodes order.** `01_`, `02_`, ... where sequence matters.
4. **Every working folder has a contract.** A `CONTEXT.md`: inputs, process, outputs, and check. See [assets/templates/stage-CONTEXT.md](assets/templates/stage-CONTEXT.md).
5. **Factory vs. product.** Stable reference material (rules, voice, schemas, templates) lives apart from per-run artifacts (outputs, drafts).
6. **Every step ends at a check.** Nothing advances until it passes the check named under `## Check` (human, script, or small model writing `check.md` starting with `pass` or `fail: <why>`).
7. **Load only what the step needs.** A step reads its contract, references, and inputs (under ~8,000 tokens), never the whole workspace.
8. **Plain text, linkable, queryable.** Markdown + YAML frontmatter, relative links that resolve, one home per fact.
9. **Status lives on disk.** What exists, or one status line in the file it describes; generated indexes (`_index.md`) are built by script.
10. **Instantiate by copying.** New units of work copy from templates in `_templates/`; scripts live in `_tools/`.

## Choose a mode

- **Build**: from a described repeating process, idea, or problem.
- **Restructure**: an existing folder, repo, or vault that needs ICM structure.

## Three primitives

- **Sequence**: numbered folders where each step's `output/` feeds the next step's input.
- **Shelf**: a folder of same-shaped files copied from one template.
- **Catalog**: a small pointer file (`AGENTS.md`, `CONTEXT.md`, generated index) that stores no content.

## Build mode

1. **Extract the structure from dialogue.** Ask a few focused questions: repeating unit of work, start-to-finish run and check points, stable reference rules vs. per-run inputs, final deliverable, and who else reads it.
2. **Pick the form.** Read [references/forms.md](references/forms.md) and select from **Pipeline**, **Record library**, **Knowledge bundle**, **Context map**, or **System map**.
3. **Scaffold the smallest structure that carries the work.** Copy needed starters from `assets/templates/` and scripts from `scripts/` into `_tools/`. Do not create speculative stages or empty "misc" buckets. If the job fits in one saved prompt, say so and skip building a workspace.
4. **Write the contracts.** Create root `AGENTS.md` (from [assets/templates/entry.md](assets/templates/entry.md)), root `CONTEXT.md`, one `CONTEXT.md` per working folder, and optional `setup/questionnaire.md`.
5. **Validate with the walk test** (below).

## Restructure mode

1. **Inventory before touching.** List the tree, roles, last-touched status, and references. Never delete or move in this pass.
2. **Find the hidden form.** Confirm the repeating unit and entry/exit points with the owner.
3. **Classify every file** into **Catalog**, **Contract**, **Factory** (`_shared/`), **Product** (`output/` or record folder), or **Dead** (propose `_archive/`, never delete, only after checking references).
4. **Find what points at each file before proposing a move.** Check internal links, sibling `../` paths, symlinks, and ask the owner about external consumers (other repos, scripts, scheduled jobs, agent configs).
5. **Propose before moving.** Present the target tree and migration map (old path, new path, role, referrers) and wait for explicit approval.
6. **Migrate: copy, verify, then remove.** Confirm the workspace is backed up or version-controlled first. Check for case-folded collisions on Windows/macOS (`CONTEXT.md` vs `context.md`) before renaming. Copy, verify parity (file count and content hash), then remove originals while updating referrers.
7. **Validate with the walk test.**

## The walk test

Walk the result cold as an agent with no prior memory:

- Open root `AGENTS.md`: can you orient and locate the current task within at most two extra reads?
- Pick any working folder: does its `CONTEXT.md` name exact input paths, the job, the output, and the check?
- Is status readable purely from disk (including any `check.md` verdicts)?
- Is any routing file holding content, or any fact duplicated in two places?
- Does `python -I _tools/links.py` pass (every internal link and contract input resolves)?
- Does one contract plus its inputs stay under ~8,000 tokens?

## Guardrails

- **Don't over-structure.** Only climb from chat -> prompt/skill -> folder pipeline when the work genuinely repeats.
- **Let it harden.** Fold unused stages, script deterministic checks, and split growing contracts.
- **Know where ICM loses.** Real-time multi-agent concurrency, high-throughput multi-user services, and dynamic mid-pipeline branching belong in application code.

## References

- [references/core.md](references/core.md): context hierarchy, contract format, naming, and library rules.
- [references/forms.md](references/forms.md): the five forms, skeletons, and failure modes.
- [references/system-map.md](references/system-map.md): audit pipeline for a System map.
- [references/bundle-from-sources.md](references/bundle-from-sources.md): building a quote-verified Knowledge bundle from sources.
- Templates in `assets/templates/` (`entry.md`, `CONTEXT.md`, `stage-CONTEXT.md`, `questionnaire.md`, and form-specific starters).
- Optional stdlib Python helpers in `scripts/` (`links.py`, `viz.py`, `index.py`, `quotes.py`).
