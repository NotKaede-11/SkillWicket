---
name: web-design-evidence
description: Gather public website design references, audit existing brand tokens, choose current web platform features, or verify a rendered site with your host browser or optional BrowserOS Neo diagnostics.
---

# Web design evidence

For reference discovery use the [design directory](references/directory.md). For repeatable local checks see [browser verification](references/browser-checks.md).

Choose the relevant evidence route using your host's connected browser/QA tool (or optional `neo-*` workflows from `optional/browseros-neo/` when BrowserOS Neo is installed). For a reference brief, inspect supplied URLs or public [Awwwards](https://www.awwwards.com/) collections (use `neo-reference-batch-capture` when available). Inspect composition, type, density, interaction and motion in context. Record only reusable design principles and source links, then create an original design. Use `motion-graphics` for complex choreography or filming.

For a blank-slate or reference-led visual direction, or when a rendered design feels templated, use [visual-references-and-finish.md](references/visual-references-and-finish.md). Choose a source suited to the brief, then check the finished surface for clarity, evidence and useful detail.

For matching a user's existing brand, start from its project tokens or DESIGN.md. For an authorized live brand audit, inspect computed typography, palette, radii, shadows, spacing and CSS variables (`neo-brand-token-extract` when installed), then map them to semantic roles. [Dembrandt](https://github.com/dembrandt/dembrandt) documents extraction tooling, and [Dembrandt Skills](https://github.com/dembrandt/dembrandt-skills) describes applying tokens across components, states and themes. Verify outputs before treating observations as an authoritative token system.

For a web platform API choice, use the optional `modern-web-guidance` skill (pinned [Modern Web Guidance](https://github.com/GoogleChrome/modern-web-guidance) `v1.0.5`) when installed, or current MDN/web.dev compatibility evidence for the audience. Verify focus, keyboard and fallbacks with the existing accessibility guidance. Favor native platform behavior where it fits the actual requirements.

For hands-on website QA, check desktop (`1440x900`) and mobile (`390x844`) renders, overflow, broken images, and interactive controls (`neo-responsive-ui-qa`, `neo-site-health-sweep`, or `neo-flow-smoke-test` when installed; otherwise use your host's browser tool). Use [Chrome DevTools MCP](https://github.com/ChromeDevTools/chrome-devtools-mcp) when connected for performance traces, console or request diagnostics in an isolated Chrome profile. Launch the local development server using its project workflow. Capture reproducible evidence and recheck the affected flow after fixes.
