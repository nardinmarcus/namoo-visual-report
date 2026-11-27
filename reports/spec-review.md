# Spec Review

- Reviewed at: 2026-11-27
- Version: `0.2.0`
- Candidate SHA-256: `e41168db8c72e1d52f2a781a3dbc99d7aab4280481b96dff8cae6fe5e667b82a`
- Digest scope and reviewer: same as `standards-review.md` (self-review by the authoring agent)
- Result: **PASS** against the requests made in the improvement conversation, with the deferred items listed

The original 0.1.0 requirement mapping still holds for capabilities this work did not touch (four modes, asset modes, image providers, QuickShare); those rows are not repeated.

## Requirement mapping

| Requested | Implemented evidence | Result |
|---|---|---|
| Fix the first batch of visual defects | Six theme colours for donuts; fluid HTML bars; renderer chrome follows `lang`; status aliases; right-aligned numeric columns; checker no longer rejects ordinary words. `tests/test_regressions.py` | Pass |
| Apply the suggested visual improvements | Chapter/block/item heading levels; two metric columns on phones; sticky first column and stacked action cards; value labels on grouped bars and line ends; proportional zero line; localized footer | Pass |
| Adopt the side-by-side draft | Tinted panels only for the takeaway, callouts and toned metrics; ruled findings list; quote and open-question styles | Pass |
| Continue with items 7–11 | 960px column; content-sized timeline dates; neutral dark takeaway; sticky contents bar; serif `editorial` headings | Pass. The user did not choose between restyling and deleting `editorial`; restyling was chosen because deletion would break existing Report IR files |
| Finish the review and the `package_validation` block | Both reviews redone against one digest; block traced to the validator running without PyYAML | Pass for this package. The validator's silent empty parse belongs to `namoo-skill-creator` and was not changed |
| Browser check without Playwright | `browser_check.py --engine auto` falls back to an installed Chromium-family browser; same pass/fail rules for both engines; `BLOCKED` only when neither exists. `tests/test_flow.py`, `reports/browser-check.json` | Pass on macOS with Google Chrome |
| Lint the Report IR before building | `build_report.py --validate` lists every error with block number and type; the restraint rules surface as warnings in the output and in the build receipt; bundled fixtures lint clean | Pass |
| Test on a recent real-world planning note | 17 KB planning note rebuilt in isolation; lint, structural and browser checks pass; six defects found from screenshots and fixed with tests | Pass |
| Four cards as 2+2, not 3+1 | `balanced_rows`; cards up to 3 per row, metrics up to 5 | Pass |
| Row-level marker for totals | `total_rows` on `table` and `comparison` | Pass |
| Fold the appendix by default | `heading.collapsed`; contents link opens it; everything opens for print | Pass |
| Footer about the report, not the tool | Default footer is title plus `meta`; optional `footer` field | Pass |

## Behaviour changes a user of 0.1.0 will notice

- A Report IR with several broken blocks now fails with all of them listed instead of the first one. Error text for a single failure is unchanged apart from the `block N (type):` prefix.
- Build receipts gain a `warnings` array. Warnings never fail a build.
- `document` and `discussion` reports default to the `editorial` theme and therefore now show serif headings.
- Reports are narrower (960px) and the contents bar stays visible while scrolling.
- Without `description` no subtitle is shown.

## Boundaries preserved

- No upload, QuickShare call, publication, catalog change or runtime projection was performed.
- No new block type, theme or dependency was added. Three optional fields were added at the user's request: `total_rows`, `heading.collapsed` and top-level `footer`.

## Deferred

- Independent review, provider-backed comparison and human blind preference.
- Executing the Playwright engine path, and the fallback on Windows and Linux.
- Lint thresholds (6 metrics, 3 emphasised fragments, 2 toned cells, 14-character pills, 3 callouts, 8 flat titles) are taken from the written guidance and one real report; they have not been tuned against a corpus.
