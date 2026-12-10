---
name: neo-ecommerce-fact-check
description: Verify rendered ecommerce product title, price, currency, availability, and variants against embedded JSON-LD Product or Offer structured data in one BrowserOS Neo run call.
license: MIT
---

Use before publishing or auditing ecommerce product pages to catch mismatches between what shoppers see and what search crawlers read.

## Workflow

1. Call `mark_skill_run` with `name: "neo-ecommerce-fact-check"` if supported.
2. In one `run` call, open the product page via `browser.open(url)`, run `page.evaluateInPage()` (reading `.value`) to parse all `script[type="application/ld+json"]` `Product`/`Offer` entries alongside visible title, price, currency, stock badge, SKU, and variant selectors, compare them in JS, and close the tab in `try / finally` with `page.close()`.
3. Report exact matches and every discrepancy in price, currency, availability, or variant mapping.

## Guardrails

- Strictly read-only: never click add-to-cart, buy, or checkout actions during verification.
