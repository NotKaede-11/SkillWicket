---
name: static-site-integrity
description: Build or verify small static sites with generated content, hashed assets and distinct preview/production metadata. Use for portfolios, project showcases and download pages where privacy or factual attribution matters.
---

# Static site integrity

Preserve the existing build system. For a small new static site, native Node
filesystem, path and crypto APIs can be sufficient; choose a framework only
when the requested behavior warrants one.

## Build from one content model

Generate human-facing pages and optional machine-readable summaries from the
same maintained facts. Fail on unresolved template tokens, escape values for
their output contexts and use safe serialization for embedded structured data.
Hash assets after transformations and update every reference to the emitted
filenames. Hashed filenames improve cache invalidation; they do not guarantee
fresh HTML or service-worker state.

## Separate deployment contexts

Use an explicit canonical origin for production. Keep localhost and preview
origins out of production metadata; keep production claims out of local previews
when they would be misleading. Verify canonical URLs, social images, sitemap
entries, internal links and anchors in the generated output.

Use preview indexing controls deliberately. `robots.txt` and `noindex` are
crawler instructions, not access control. Private content must stay out of the
artifact or require actual authorization.

## Preserve public boundaries

For personal project cards, describe architecture without copying private app
links, balances, transaction screenshots or workstation paths. Use synthetic
illustrations when a real screenshot contains sensitive data. Attribute each
benchmark to its measured version, list, time control, date and uncertainty.
Keep local estimates separate from official ratings. A competitive Elo value
is not a customer review and should not be presented as one.

For native downloads, browser platform data can suggest an OS/architecture but
does not establish CPU instruction-set support. Offer an explicit build selector
and a compatible fallback; keep AVX2/BMI2/AVX-512 requirements visible and avoid
guaranteeing that an inferred recommendation will execute.

If implementing provider handoffs, use a native accessible dialog, encode the
user's prompt, disclose that it leaves the site and provide a copy fallback.
Verify current provider behavior before relying on prefilled URLs; follow any
user-selected providers without making old project exclusions universal.

Verify generated pages, asset references, missing tokens, privacy boundaries,
preview/production output, keyboard dialog behavior and responsive rendering.
Optional `llms.txt` output is a discovery aid, not a guarantee that any service
will ingest it. Report only checks performed; build success is not deployment.
