# Optional BrowserOS Neo Workflows

These 12 skills are **optional** and live outside `skills/` so users who do not use BrowserOS Neo never load dead browser skills into their agent prompt.

Each `neo-*` skill executes inside one bounded BrowserOS Neo `run` call with `Promise.all` parallelism and automatic cleanup of temporary tabs.

## Install

Run the interactive installer from the repository root and opt into **BrowserOS Neo**:

```bash
python install.py
```

Or copy only the folders you want into your host's skills directory. For BrowserOS Neo startup and 4-step reconnect recovery, see [browser-readiness.md](../../skills/task-skill-router/references/browser-readiness.md).
