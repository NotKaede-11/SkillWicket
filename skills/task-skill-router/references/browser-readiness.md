# BrowserOS Neo startup and reconnect

Prefer connected Neo for research and everyday browser QA. Use the live tool
descriptions for exact parameters. Name the session early with a short,
non-sensitive label and use a task-owned tab for exploration. Use snapshots,
visible page evidence and action readback to verify effects.

## Startup by host

- **Desktop MCP hosts:** Start the installed Neo app using the operating
  system's launcher. Use Neo's MCP Connections setup for that host, then refresh
  tool discovery, reload the connection or start a new session as supported.
- **Antigravity:** Start Neo before the first Neo MCP call. A session can
  retain its initial connection error after Neo starts. If that happens, use a
  supported MCP reload or a fresh session and check again.
- **Optional Windows launcher:** From an authorized PowerShell session run
  `Start-Process -FilePath $neoExecutable -WindowStyle Hidden` with
  `$neoExecutable` set to the verified executable from the local installation.
  Use the host's normal approval path for desktop or loopback access.

Verify attachment with a real MCP call such as `tabs` with `action=list`.
An app launch or endpoint handshake only establishes local readiness. Diagnose
a stale page or profile using live tool results before treating it as a transport
failure. After one unsuccessful reconnect, report the failure and the reload
or new session needed. Disclose any permitted fallback for public research.
Keep authenticated work in the selected browser session.

## Continue the same task

Carry the session handle across calls and record the task group ID and selected
profile. After reconnecting without a handle, list tabs and find the previous
group by ID. When opening a new tab there, pass its `groupId` to `tabs` with
`action=new`. If the host returns `target_reselect_required`, confirm the
previous profile, resolve its live ID, call `browser_target` with `action=set`
and retry once in that group. Use `browser_target` with `action=get` to inspect
the current selection and the reported Default profile. Preserve ownership of
existing tabs and close only tabs owned by the active task.

Use isolated Chrome DevTools for console, network and performance diagnostics
when connected. Reproduce against the relevant test surface in its isolated
profile. Keep dedicated-browser sign-ins and routine UI verification in Neo.
