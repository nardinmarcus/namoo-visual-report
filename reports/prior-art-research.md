# Prior-Art Research

- Researched at: 2026-11-26
- Queries: `visual HTML report generator`, `document to visual report`, `data storytelling HTML report`, `meeting notes visual report`; second pass: `self contained HTML report skill`, `standalone HTML report template`, `visual report HTML scaffold`, `document report visual components`
- Catalogs: skills.sh, SkillsMP; canonical GitHub source and license metadata reviewed directly
- Discovery: 106 candidate families in the first pass and 163 in the self-contained pass; keyword collisions were not treated as relevant prior art
- Rating evidence: unavailable. skills.sh values below are install telemetry, not ratings or correctness; SkillsMP/GitHub stars are repository attention, not skill-specific quality

## Shortlist

| Candidate | Relevance | skills.sh installs observed 2026-11-26 | Quality/trust evidence | Adopt | Reject | License |
|---|---|---:|---|---|---|---|
| [composing-html](https://github.com/oaustegard/claude-skills/tree/main/composing-html) | JSON-spec → composer → single HTML with checker | 14 | Actual composer, report templates, checker, and tests inspected | Typed build pipeline, inline chrome, deterministic checks | Fixed palette and unrelated template inventory | MIT |
| [html-artifacts](https://github.com/joshuadavidthomas/agent-skills/tree/main/html-artifacts) | Offline visual documents with strong QA | 37 | SKILL, component contract, QA guide, and inline script inspected | Observed/inferred/proposed, true-offline output, browser/mobile/accessibility gate | Codebase-specific scope and presentation modes | MIT |
| [Dossier](https://github.com/sleeplessv/relentless-data-skills/tree/main/skills/dossier) | Conclusion-first visual report with figure grammar | 6 for current `dossier`; 22 for former `visual-report`, kept separate | Current SKILL, visual language, HTML recipes, writing guide, scaffold, and render-check source inspected | Answer box, key findings, captions, Sources/Limits, visual-family routing | Locked house style, CDN libraries, mandatory grill loop | Apache-2.0 |
| [markdown-to-html-report](https://github.com/zheli/agent-skills/tree/main/skills/markdown-to-html-report) | Direct text/Markdown to portable HTML | 13 | SKILL and license inspected | Preserve meaning, companion HTML, no-network option, opt-in publishing | GitHub Pages, encryption, decks beyond core scope | MIT |
| [richdoc](https://github.com/thilinatlm/agent-skills/tree/main/richdoc) | Rich closed component vocabulary | 12 | SKILL, elements/export references, research template, CLI/assets inventory inspected | Small closed vocabulary and semantic decision/reference blocks | Large CLI, Kroki/CDN first-render paths, broad export surface | MIT |
| [tufte-report](https://github.com/glebis/claude-skills/tree/main/tufte-report) | Editorial narrative plus data | 203 | SKILL, components, charts, and tokens inspected | Data-ink ratio, narrative/chart pairing, sparkline/small-multiple principles | CDN Chart.js/fonts, fixed Tufte style, arbitrary section cap | MIT |
| [rich-html](https://github.com/n0an/rich-html-skill) | Bundled document/deck/interactive templates | 4 | SKILL, document format, and design-system references inspected | Document navigation, tables, progressive disclosure | Default dark theme, broad interactive/deck scope, Mermaid CDN path | MIT |

Additional mechanism references: Namoo-owned `namoo-image-upload` and `namoo-quickshare` for provider APIs, credential boundaries, idempotency, and recovery. Public-provider checks used the official [Catbox API](https://catbox.moe/tools.php), [Catbox FAQ](https://catbox.moe/faq.php), and [0x0.st](https://0x0.st/) documentation. Anonymous hosting remains optional and is not a default runtime dependency.

## Contribution ledger

### Keep

- Compose from a typed intermediate representation instead of unconstrained page generation.
- Keep the static story complete, with sources, limitations, responsive layout, and browser verification.
- Preserve source meaning and keep publication opt-in.

### Adapt

- Replace external renderer orchestration with a package-internal Python stdlib composer and inline SVG.
- Replace CDN chart/diagram libraries with a small built-in chart vocabulary.
- Split image handling by content semantics and delivery mode: semantic HTML, inline, local assets, existing URL, private host, or explicitly approved anonymous host.
- Reduce broad report frameworks to four user-centered modes: document, research, meeting, discussion.

### Reject

- Runtime dependencies on `lieflat-charts`, `archify`, `baoyu-design`, `namoo-image-upload`, or `namoo-quickshare`.
- Silent fallback to anonymous public image hosting when inline size grows.
- Remote fonts, chart CDNs, Kroki/diagram services, arbitrary raw HTML injection, and mandatory house style.
- Treating catalog installs or repository stars as proof of output quality.

### Invent

- A self-contained `Report IR → internal block router → inline SVG/HTML → QA` pipeline for these exact mixed-material scenarios.
- Content-aware image conversion and provider-neutral asset fallback with `.assets.json` receipts.
- Meeting-specific decision/proposal/action/open-question semantics in a portable report package.
- Optional independent Namoo/Catbox/0x0/custom image adapters and QuickShare create/resume adapter.

## Created skill advantages

- **Design advantage:** the package explicitly owns rendering and QA, unlike an orchestrator that requires other Skills; generated HTML can be fully offline.
- **Design advantage:** asset behavior is provider-neutral and privacy-preserving by default, rather than requiring the author's private Image Host key.
- **Validated advantage:** four bundled modes produce real HTML and pass deterministic fixture/output assertions; see `output-quality.json` and `runtime-verification.json`.
- **Hypothesis:** the closed vocabulary may improve consistency across real documents, but provider-backed comparison and human blind preference review remain missing evidence.

## Missing evidence

- No provider-backed with-skill/baseline model run.
- No completed human blind A/B review; generated review packs remain pending.
- No real Namoo/Catbox/0x0/custom upload or QuickShare public-URL verification was performed in this creation task.
- No clean isolated installation or cross-platform runtime test yet.
