# Standards Review

- Reviewed at: 2026-11-27
- Version: `0.2.0`
- Candidate SHA-256: `e41168db8c72e1d52f2a781a3dbc99d7aab4280481b96dff8cae6fe5e667b82a` (computed with `skillops_contract.package_digest`)
- Digest scope: every package file except `reports/standards-review.md`, `reports/spec-review.md`, `reports/creation-handoff.md`, `reports/release-check-local.json` and `reports/skillops/`
- Reviewer: the authoring agent, in the same session that made the changes. This is a self-review against the package contract, not an independent review.
- Result: **PASS** for the local Production package contract, with the evidence limits below

The 0.1.0 review (digest `c1243848…`) is superseded; its findings that still hold are restated here rather than assumed.

## Routing and interface

- `name`, trigger/exclusion `description`, `argument-hint`, `compatibility` and `metadata.version` are present; manifest, `SKILL.md`, `NOTICE.md` and Skill IR all read `0.2.0`.
- `validate_skill.py` reports no failures when run with PyYAML available (`uv run --with pyyaml`). Without PyYAML the validator returns an empty mapping for any YAML file and reports four "missing interface" failures; that was the cause of the `package_validation` block recorded against 0.1.1, and `agents/interface.yaml` itself needed no change for it.
- Initial-load estimate is within the 1000-token Production budget. Adding the lint and browser steps first pushed it to 1075; the `ddmc` theme hint moved to `references/report-patterns.md` and asset-mode detail stayed in `references/asset-strategy.md` to recover the room. No instruction was dropped without a reference carrying it.
- `agents/interface.yaml` degradation now names the real condition (`no_browser`) instead of `no_playwright`.

## Package and resource boundaries

- Exactly one root `SKILL.md`. Root keeps routing, the six-step workflow, output contract and SkillOps; lint rules and browser-engine detail live in `references/quality-gates.md`.
- New module `scripts/lint_ir.py` holds no rendering logic: it calls `render_block` per block so the renderer stays the single definition of what a block accepts, and adds only the judgement rules.
- Core remains Python standard library only; no other Skill is imported. `browser_check.py` launches a browser already installed on the machine and bundles none.

## Runtime and trust

- Escaping was re-tested after the renderer changes: a payload of script tag, `onerror` image, quotes and `{{body}}` appended to every string field of a full-vocabulary report produced no raw tag or event attribute, expanded no template key, and passed `check_report.py --offline`. This found one defect, fixed before this digest: the checker rejected a report whose text quoted `{{body}}`; its patterns are now anchored to the template's own tags.
- New inline `style` attributes carry only numbers formatted by the renderer (`--label-w`, `--neg`, bar widths); status text is never used as a class name; `data-label` values are escaped.
- `browser_check.py --offline` adds a DNS black-hole rule to the browser, uses a throwaway profile directory, and reports `BLOCKED` (exit 2) when neither Playwright nor a browser is usable. `VISUAL_REPORT_BROWSER` is authoritative when set, so a wrong path blocks instead of silently falling back.
- Upload, QuickShare and image-provider code paths are unchanged since 0.1.0 and were not re-exercised against live services.

## Evaluation

- 46 unit tests pass (`tests/`), plus 3 contract tests in `evals/`. `tests/test_regressions.py` and `tests/test_flow.py` were written before each change and failed first.
- Trigger smoke 24/24; four recorded output cases pass after three assertion updates that follow intended output changes (`id="sources"`, `bar-chart hbars`, anchored placeholder patterns).
- `reports/browser-check.json`: the four bundled fixtures PASS at 390px and 1440px through the `chromium-cli` engine; the screenshots were opened and read.

## Evidence limits

- No independent reviewer, no provider-backed behaviour run, no human blind preference.
- The Playwright engine path was refactored but not executed here (Playwright is not installed); only the fallback engine has run.
- `chromium-cli` evidence comes from a harness copy; its documented limits apply. Only Google Chrome on macOS was exercised; the Windows and Linux browser paths are untested.
- Clean isolated install and cross-platform behaviour remain missing evidence.
- `reports/runtime-verification.json`, the blind-review pack and prior-art reports describe 0.1.0 and were not regenerated.

## Real-data trial before this digest

A 17 KB real-world planning note (eighteen tables, three scenarios, nine regions plus subtotal rows) was rebuilt as a `document` report in isolation; nothing was uploaded and the source was not modified. It linted clean, passed the structural check and passed the browser check at both widths. Reading the screenshots found six defects, all fixed in this candidate with tests:

- a metric pill overflowed its card once six cards share a row;
- a numeric column containing `-` placeholders lost its right alignment;
- the contents highlight did not move after clicking a contents link, because the target landed outside the observer band (the observer is replaced by a scroll-position rule);
- a percentage donut printed each share twice;
- a four-column numeric table needed horizontal scrolling on a phone;
- a short first column was squeezed to three lines beside a long text column.

The trial also showed one gap that was not changed: subtotal rows can only be set apart by marking every cell `strong`; there is no row-level marker in the Report IR.

After the trial the user asked for four further changes, all in this digest: cards and metrics are split into rows of near-equal length (four cards are 2+2); tables accept `total_rows`; a `heading` accepts `collapsed` for reference chapters, with lint warnings when a conclusion block sits inside one; the footer shows the report title and `meta` (or the new `footer` field) instead of text about the tool. `total_rows`, `collapsed` and `footer` extend the Report IR and are documented in `references/report-ir.md`.
