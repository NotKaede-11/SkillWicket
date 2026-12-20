# Local UI checks

Use an approved, synthetic local preview with no live services. Run from a project that already has Node 20+ and Playwright 1.48+ with Chromium, or playwright-core with UI_CHROME set to the browser executable. No global install is required. Replace the skill directory and preview URL below.

```sh
node "<skill-dir>/scripts/check-ui.mjs" http://127.0.0.1:3000/
```

The checker opens fresh, unsigned browser contexts at 1440×900, 1280×800, 768×1024 and 390×844. The smallest uses reduced motion. It blocks routed external requests and methods other than GET and HEAD, closes intercepted WebSockets and blocks service workers. Use trusted previews only. Browser routing is not a security sandbox. A GET can still trigger side effects on a misconfigured service.

Read errors separately from review hints. Broken local resources, uncaught page errors, missing ID references and horizontal overflow fail the command. Repeated treatments and uncertain accessible names require judgment. Blocked integrations leave gaps. The check samples initial render only. Supply a separate URL for each page. Use native browser checks if the dependency is unavailable.

Always inspect the actual renders and test critical tasks with keyboard and touch. Check visible focus, dialog dismissal, loading, empty, failure and success states. Watch motion in real time and with reduced motion. Retest after fixes. A green report cannot establish originality, accessibility or functional completeness.
