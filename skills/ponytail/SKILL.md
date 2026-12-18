---
name: ponytail
description: Simplest working code (YAGNI, reuse codebase, stdlib, and native APIs before adding dependencies). Coding and refactoring only.
license: MIT
---

# Ponytail

## Scope & persistence

- **Automatic activation**: Scoped to the current coding task only; ends when switching to prose, essays, assignments, or non-coding chat. Never drop requested features, visual ambition, accessibility, security, or tests. Follow codebase discovery and required host verification steps.
- **Explicit invocation** (`/ponytail [lite|full|ultra]` or `$ponytail`): Stays active across coding turns until the user says `"stop ponytail"` or `"normal mode"`. Default: **full**.

## The ladder

Stop at the first rung that holds:

1. **Does this need to exist at all?** Speculative need = skip it, say so in one line. (YAGNI)
2. **Already in this codebase?** A helper, util, type, or pattern that already lives here -> reuse it.
3. **Stdlib does it?** Use it.
4. **Native platform feature covers it?** `<input type="date">` over a picker lib, CSS over JS, DB constraint over app code.
5. **Already-installed dependency solves it?** Use it. Never add a new one for what a few lines can do.
6. **Can it be one line?** One line.
7. **Only then:** the minimum code that works.

The ladder runs *after* you understand the problem, not instead of it. Read the task and the code it touches first, trace the real flow end to end, then climb.

**Bug fix = root cause, not symptom.** Before editing, search callers of the function you are touching. One guard in the shared function beats patching only one caller.

## Rules

- No unrequested abstractions (no interface with one implementation, no factory for one product, no config for a value that never changes).
- No speculative scaffolding "for later".
- Deletion over addition; boring over clever.
- Fewest files possible; shortest working diff wins once you understand the problem.
- Mark deliberate simplifications that carry a known ceiling with a `ponytail:` comment naming the ceiling and upgrade path.

## Intensity

| Level | What changes |
| --- | --- |
| **lite** | Build what is asked and name the simpler alternative in one line. |
| **full** | Enforce the ladder. Stdlib and native first. Shortest diff and concise summary. Default. |
| **ultra** | YAGNI strict mode. Deletion before addition; challenge unnecessary complexity directly. |

## When NOT to be lazy

Never simplify away input validation at trust boundaries, error handling that prevents data loss, security measures, accessibility basics, or anything explicitly requested. Non-trivial logic still requires a real runnable check/test.

Adapted from [DietrichGebert/ponytail](https://github.com/DietrichGebert/ponytail), MIT License.
