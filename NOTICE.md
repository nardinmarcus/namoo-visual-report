# Notices and Provenance

This package was designed and implemented for Namoo Visual Report. No third-party runtime CSS, JavaScript, font, chart library, template, or image asset is vendored in version 0.2.0.

The following sources were inspected on 2026-11-26 for mechanisms and engineering patterns. Their names and licenses are retained as provenance, not as evidence of this package's output quality:

- `composing-html`, oaustegard/claude-skills, MIT — JSON-spec composition, inlined page chrome, deterministic checks.
- `html-artifacts`, joshuadavidthomas/agent-skills, MIT — evidence classes, true-offline packaging, browser and accessibility QA.
- `Dossier`, sleeplessv/relentless-data-skills, Apache-2.0 — conclusion-first report slots, visual-family selection, captions, sources, and limits.
- `markdown-to-html-report`, zheli/agent-skills, MIT — source-faithful companion HTML and no-network output policy.
- `richdoc`, thilinatlm/agent-skills, MIT — closed semantic component vocabulary and report-specific recipes.
- `tufte-report`, glebis/claude-skills, MIT — narrative/data integration, restrained charts, and data-ink principles.
- `rich-html`, n0an/rich-html-skill, MIT — portable document components and progressive disclosure.

Namoo-owned `namoo-image-upload` and `namoo-quickshare` informed the provider APIs, credential boundaries, idempotency, and recovery behavior. The adapters in this package are independent implementations and do not require those Skills at runtime.

Catbox and 0x0 are unnamed third-party services only when explicitly selected by the user. Their service terms, availability, retention, and privacy policies are not controlled by this package.
