# Workflow checks

The validator limits each description to 200 characters, combined core descriptions to 3,400 characters, each normalized entry to 10 KiB and the router to 4,800 characters. These are review budgets. Token counts vary by model. Measure actual usage separately with the [evaluation procedure](validation.md).

The [tool profiles](../skills/task-skill-router/references/profiles.md) guide tool selection without changing host settings. The [browser verifier](../skills/web-design-evidence/references/browser-checks.md) runs only when explicitly invoked. Its local origin guard is specific to that browser session.

Design influences include [cec-harness](https://github.com/Christian-Carvajal/cec-harness) for separating mechanical interface checks from visual review and limiting default context. The implementation here is independent. No external hooks are enabled.

The optional [profile filter and file guard](../skills/task-skill-router/references/profiles.md) use Python's standard library and never change host settings. The browser CI job runs a synthetic fixture separately from normal installs. Privacy pattern checks cover frontend source, templates and common config files as well as documentation. Check release archives, filenames, licenses and actual data manually, especially generated or binary files.
