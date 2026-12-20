# Local UI checks

Use an approved, synthetic local preview with no live services. Run from a project that already has Node 20+ and Playwright 1.48+ with Chromium, or playwright-core with UI_CHROME set to the browser executable. No global install is required. Replace the skill directory and preview URL below.

```sh
node "<skill-dir>/scripts/check-ui.mjs" http://127.0.0.1:3000/
```

The checker opens fresh, unsigned browser contexts at 1440×900, 1280×800, 768×1024 and 390×844. The smallest uses reduced motion. It blocks routed external requests and methods other than GET and HEAD, closes intercepted WebSockets and blocks service workers. Use trusted previews only. Browser routing is not a security sandbox. A GET can still trigger side effects on a misconfigured service.

Read errors separately from review hints. Broken local resources, uncaught page errors, missing ID references and horizontal overflow fail the command. Repeated treatments and uncertain accessible names require judgment. Blocked integrations leave gaps. The check samples initial render only. Supply a separate URL for each page. Use native browser checks if the dependency is unavailable.

Always inspect the actual renders and test critical tasks with keyboard and touch. Check visible focus, dialog dismissal, loading, empty, failure and success states. Watch motion in real time and with reduced motion. Retest after fixes. A green report cannot establish originality, accessibility or functional completeness.

## Read the evidence

Review `findings` by viewport and selector. Inspect the element in its actual layout. Up to 80 examples are returned per width without copying text or form values. The heuristics flag tiny controls or body copy, covered button centers, positive tab order, clipped text, oversized headings, off-screen width and continuous animation in reduced-motion mode. These can be intentional. Check exceptions such as inline links, padding around controls, scrollers and animations essential to meaning. Avoid mechanical restyling.

An external redirect fails the run. Same-origin requests are fetched without automatically following redirects. The checker buffers fetched responses, so avoid streaming or very large previews. If a page needs live data, use the project's authenticated test environment and normal browser controls separately. For a regression, capture the smallest failing selector, change the source, rerun that width and check neighboring widths. Preserve before and after evidence outside public folders.

## Visual review decisions

At phone and tablet widths Chromium uses mobile viewport behavior. Check the actual device separately for hardware, keyboard and browser differences. Missing viewport metadata is a review item. See [WCAG target size guidance](https://www.w3.org/WAI/WCAG22/Understanding/target-size-minimum.html) for spacing and exceptions to the 24 CSS pixel heuristic.

| Finding | How to decide | Evidence after a change |
|---|---|---|
| repeated-panels | Four equally styled, padded, rounded siblings can flatten priority. Compare a list, a featured lead and the current composition. Keep repetition when equal items need comparison. | Can a visitor find the primary item at a glance on both widths? |
| indistinct-actions | Check adjacent equal labels against their destinations and accessible names. | Keyboard and spoken labels distinguish actions without relying on position. |
| heading-skip | Inspect the rendered outline and reading order including conditional content. | Section levels match their relationships after expansion. |
| keyboard-reach | Check custom buttons with Tab, Enter and Space. Verify any composite widget's actual keyboard model. | The intended path works without a pointer and focus returns predictably. |

For each flagged region save a local before/after capture at the same size and state. Record a decision and observable reason to change or keep it. Compare with typography and color stripped away. A hero, project index and contact page should each support their own task. A clean scan cannot assess originality. All four findings are advisory.
