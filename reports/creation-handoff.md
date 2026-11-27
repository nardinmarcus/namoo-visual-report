# Creation Handoff

## 1. Result

- Skill: `namoo-visual-report` `0.1.0`
- Job: turn mixed documents, research, meetings, and discussions into source-faithful visual HTML through a self-contained renderer, with explicit optional image hosting and QuickShare creation.
- Local path: `skills/namoo-visual-report`
- Status: local Production package created, reviewed, adopted in `skill-catalog.json`, and projected to active tool directories via `skill-sync sync`. Standalone public GitHub publication and clean-install verification were not performed. User-requested live QuickShare/Image Host trials (v1/v2/v3) passed.

## 2. Reference skills studied

- [composing-html](https://github.com/oaustegard/claude-skills/tree/main/composing-html), MIT. Its actual composer/checker/tests were inspected on 2026-11-26; skills.sh reported 14 installs as ecosystem telemetry, not a quality score. Learned typed-spec composition and deterministic checks; implemented in `build_report.py`, `render_blocks.py`, and `check_report.py`.
- [html-artifacts](https://github.com/joshuadavidthomas/agent-skills/tree/main/html-artifacts), MIT. Its source and QA contracts were inspected; skills.sh reported 37 installs. Learned observed/inferred/proposed separation, true-offline packaging, and real-browser/mobile gates; implemented in `content-fidelity.md`, `quality-gates.md`, and browser review.
- [Dossier](https://github.com/sleeplessv/relentless-data-skills/tree/main/skills/dossier), Apache-2.0. Current source was inspected; current dossier and former visual-report install metrics were kept separate. Learned answer/findings, visual families, captions, Sources/Limits; adapted in `report-ir.md`, `visual-language.md`, and generated page structure.
- [markdown-to-html-report](https://github.com/zheli/agent-skills/tree/main/skills/markdown-to-html-report), MIT. Source and license were inspected; skills.sh reported 13 installs. Learned source-faithful companion HTML and opt-in publishing; implemented in document mode and publishing gates.

Additional inspected mechanisms from richdoc, tufte-report, rich-html, and Namoo-owned upload/QuickShare clients are recorded in `prior-art-research.md` and `NOTICE.md`.

## 3. Absorbed and rejected

- **Keep:** typed intermediate representation, source meaning, static complete story, offline artifacts, responsive/browser/accessibility checks, opt-in publishing.
- **Adapt:** external-renderer routing became package-internal Python/SVG rendering; fixed house styles became three small themes; image handling became content-aware and provider-neutral; four modes follow reader tasks rather than source suffixes.
- **Reject:** required auxiliary Skills, CDN charts/fonts, remote diagram services, silent anonymous uploads, arbitrary raw HTML, universal online-document claims, and popularity-as-quality claims.
- **Invent:** the exact `Report IR → internal block router → SVG/HTML → offline/structural/browser QA` pipeline; `.assets.json` receipts; meeting decision/proposal/action semantics; independent image providers and QuickShare create/resume.

## 4. Advantages and highlights

- **Design advantage:** rendering and QA are owned by this package, so another user does not need the author's renderer Skills or private Image Host key.
- **Design advantage:** offline/local/share asset behavior is explicit; posters can remain visual while text/table screenshots become semantic content.
- **Validated advantage:** trigger smoke eval passes 24/24; four real recorded HTML fixtures pass all output assertions; 21 unit/contract tests pass.
- **Validated advantage:** all four modes render in Chromium at 1440px and 390px with zero page overflow and zero broken images; eight screenshots plus one contrast mobile screenshot were reviewed.
- **Validated advantage:** a real-data trial on four private trial documents (meeting, UE research, competitive proposal, poster-rich README; URLs redacted) produced passing reports; five presentation defects found in screenshot review were fixed and re-verified.
- **Design advantage (iteration):** the `ddmc` theme with borderless soft surfaces (no left/top accent borders), semantic good/medium/bad emphasis (cyan #009999, Hermès orange #F37021, cinnabar red), pill badges for key numbers/terms, restrained three-tier inline emphasis (bold / colored text / pill), plus `diverging_bars`, `grouped_bars`, `donut`, and `sparkline` cells so dense YoY/MoM tables show the conclusion before the number.
- **Hypothesis:** the closed vocabulary should improve real-world consistency, but provider-backed comparison and human blind review remain missing evidence.

## 5. Verification and limits

- `tests/test_report.py`, `tests/test_adapters.py`, and `evals/test_contract.py`: 21/21 pass.
- `trigger-eval.json`: 24/24, deterministic lexical smoke only.
- `output-quality.json`: four recorded fixtures, with-skill assertion pass rate 100%, baseline 0%; not provider-backed evidence.
- `runtime-verification.json`: real Chromium results and screenshot review; Playwright-specific script is BLOCKED in this environment, not claimed as PASS.
- Standards and Spec reviews passed against candidate SHA-256 `c12438485004b026e7b1b0e5e63ca73fe9d0570c0ee296aecd0f30462a170c3b`.
- SkillOps: explicit corrections only, per-item approval, isolated candidate with regression evidence, verified diff before separate canonical approval; no merge/publication/catalog/runtime authority is implied.
- **Missing evidence:** provider-backed model behavior, human blind preference, clean isolated install, and cross-platform behavior.

Live provider E2E passed for QuickShare reports (v1/v2/v3) and two poster assets. Catalog adoption and runtime projection are complete; standalone public publication remains opt-in upon explicit approval.

## 0.2.0 (2026-11-27)

Supersedes the 0.1.0 evidence lines above where they conflict.

- Skill: `namoo-visual-report` `0.2.0`. 0.1.1 (visual fixes, three commits) is merged; 0.2.0 adds the workflow guards on top.
- Visual: six chart colours, fluid HTML bars and donut legend, chapter hierarchy, phone tables, direct chart labels, tinted panels reserved for conclusions, sticky contents bar, serif `editorial`, renderer chrome following `lang`.
- Workflow: `build_report.py --validate` (all errors at once, restraint rules as warnings), `browser_check.py` fallback to an installed Chromium-family browser, checker placeholder patterns anchored to template tags.
- Evidence: 46 unit tests and 3 contract tests pass; trigger smoke 24/24; four recorded output cases pass; `reports/browser-check.json` shows PASS at 390px and 1440px for the four fixtures through `chromium-cli`; `validate_skill.py` passes when run with PyYAML.
- Standards and Spec reviews were redone for 0.2.0 against candidate SHA-256 `e41168db8c72e1d52f2a781a3dbc99d7aab4280481b96dff8cae6fe5e667b82a`. They are self-reviews by the authoring agent.
- **Missing evidence:** independent review, provider-backed model behaviour, human blind preference, the Playwright engine path, the fallback on Windows and Linux, clean isolated install.
- Run release checks with `uv run --with pyyaml python <namoo-skill-creator>/scripts/release_check.py . --phase local --run-tests`; without PyYAML the validator reports false interface failures.
