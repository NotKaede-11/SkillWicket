---
name: web-design-evidence
description: Gather public website design references, audit existing brand tokens, choose current web platform features, or verify a rendered site with BrowserOS Neo and browser diagnostics.
---

# Web design evidence

Choose the relevant evidence route. For a reference brief, use `neo-reference-batch-capture` (or Neo) on the supplied URLs or public [Awwwards](https://www.awwwards.com/) collections. Inspect composition, type, density, interaction and motion in context. Record only reusable design principles and source links, then create an original design. Use `motion-graphics` for complex choreography or filming.

For a blank-slate or reference-led visual direction, or when a rendered design feels templated, use [visual-references-and-finish.md](references/visual-references-and-finish.md). Choose a source suited to the brief, then check the finished surface for clarity, evidence and useful detail.

For matching a user's existing brand, start from its project tokens or DESIGN.md. For an authorized live brand audit, run `neo-brand-token-extract` to capture computed typography, palette, radii, shadows, spacing and CSS variables, then map them to semantic roles. [Dembrandt](https://github.com/dembrandt/dembrandt) documents extraction tooling, and [Dembrandt Skills](https://github.com/dembrandt/dembrandt-skills) describes applying tokens across components, states and themes. Verify outputs before treating observations as an authoritative token system.

For a web platform API choice, use the bundled `modern-web-guidance` skill (pinned [Modern Web Guidance](https://github.com/GoogleChrome/modern-web-guidance) `v1.0.4`) and current compatibility evidence for the audience. Verify focus, keyboard and fallbacks with the existing accessibility guidance. Favor native platform behavior where it fits the actual requirements.

For hands-on website QA, run `neo-responsive-ui-qa` (desktop `1440x900` + mobile `390x844` screenshots, overflow, broken images, interactive refs) and `neo-site-health-sweep` or `neo-flow-smoke-test` when applicable. Use [Chrome DevTools MCP](https://github.com/ChromeDevTools/chrome-devtools-mcp) when connected for performance traces, console or request diagnostics in an isolated Chrome profile. Launch the local development server using its project workflow. Capture reproducible evidence and recheck the affected flow after fixes.
