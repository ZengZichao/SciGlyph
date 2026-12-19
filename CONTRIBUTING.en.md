# Contributing

**Contributions of assets, QA fixes and tooling improvements are welcome; every change must pass `python3 tools/check_repo.py`.** This page covers environment, structure, naming, hard SVG rules, gates and the submission flow.

> Language: English · [中文](CONTRIBUTING.md)

## Contents

- [1. Environment](#1-environment)
- [2. Adding or editing assets](#2-adding-or-editing-assets)
- [3. Structure and naming](#3-structure-and-naming)
- [4. Hard SVG requirements](#4-hard-svg-requirements)
- [5. Quality gates](#5-quality-gates)
- [6. Commits and pull requests](#6-commits-and-pull-requests)
- [Related documents](#related-documents)

## 1. Environment

- **Python 3**: every gate uses the standard library only, with no third-party dependency.
- **Optional rendering deps**: `pip install -r requirements-dev.txt` (cairosvg / Pillow), only for the preview tools under `tools/optional/`; run `npm run previews` to rebuild the preview images.
- **Optional Node**: Node ≥ 18 and `npm i -D jsdom`, only for gallery interaction tests (`tools/reorg/gallery.test.mjs`).

## 2. Adding or editing assets

1. Place files in `assets/<category>/<subfolder>/`; name Chinese originals `NNN-slug.svg`, taking the next free three-digit number in that subfolder.
2. Assets with rendered Chinese text must ship an English variant `NNN-slug.en.svg` (derive with `python3 tools/derive_en_variants.py`, then polish).
3. Update the subfolder `manifest.json`: `name_zh`, `name_en`, `tags` (≥3), `series`, `format` and `canvas` are required.
4. Keep the category `manifest.json` and the root `assets/manifest.json` subfolder/category counts in sync.
5. `python3 tools/check_repo.py` must pass fully.
6. If categories, counts or series changed, run `python3 tools/reorg/docs_gen.py` to regenerate the docs and `CITATION.cff`.

## 3. Structure and naming

| Item | Rule |
|---|---|
| Category folder | `NNN-name/`: two-digit number + lowercase kebab-case, 12 in total |
| Subfolder | lowercase kebab-case, 1–12 per category |
| Asset file | `NNN-slug.svg` / `NNN-slug.en.svg`, slug globally unique |
| Numbering | three digits from 001, consecutive within a subfolder |
| Manifest entry | name_zh / name_en / tags(≥3) / series / format / canvas / license / license_uri / attribution |

## 4. Hard SVG requirements

- **No scripts, no external references, no embedded bitmaps**: no `<script>`, no external `href`, no `<image>` bitmaps.
- **Colors**: literal hex only (or `none` / `currentColor`); no named colors, `rgb()` or external gradient references.
- **Fonts**: Chinese text `'PingFang SC','Microsoft YaHei','Noto Sans CJK SC',sans-serif`; English variants `Inter,Helvetica,Arial,sans-serif`.
- **Minimum type size**: 7 on regular canvases, 4 on micro icons; zero label overlap and no text outside the viewBox.
- **License metadata**: every file embeds `data-license="CC-BY-4.0" data-copyright="ZengZichao"`.

## 5. Quality gates

| Command | Purpose |
|---|---|
| `python3 tools/check_repo.py` | Asset gate: structure, naming, numbering, strict manifest fields, SVG safety, licensing, CJK font stacks, minimum type size, zero label overlap, text overflow, safety-symbol symmetry, zh/en pairing |
| `python3 tools/check_site.py` | Inline data in `index.html` matches `assets/` and manifests one-to-one, and the page is self-contained |
| `python3 tools/reorg/docs_gen.py --check` | Verify every document matches the generator (no manual drift) |
| `python3 tools/derive_en_variants.py --strict` | Verify complete zh/en coverage |
| `python3 tools/legibility.py` / `tools/fix_label_overlap.py --check` / `tools/fix_text_overflow.py` / `tools/check_symbol_symmetry.py` | Locate type-size, overlap, overflow and symmetry issues individually |

## 6. Commits and pull requests

- One concern per commit; a one-line message states the scope, e.g. `assets(08): add 012-centrifuge`.
- In the PR description list the scope, the `check_repo.py` result, whether a new `.en.svg` was added and whether docs were regenerated.
- For new assets, cite the scientific basis (textbook, paper or standard) so reviewers can verify.
- **Never edit generated artifacts by hand**: `index.html`, `site/`, `README*`, `assets/*/SPEC*`, `DEPLOY*`, `NOTICE*`, `SECURITY*`, `CHANGELOG*` and `CITATION.cff` are generated — change the generator and re-run it.

## Related documents

- [README.en.md](README.en.md) / [README.md](README.md) — overview, quick start and the 12-category table
- [README-SERIES.en.md](README-SERIES.en.md) / [README-SERIES.md](README-SERIES.md) — the five visual series and three formats
- Per-category SPEC: `assets/01..12-*/SPEC.md` and `SPEC.en.md`
- [CONTRIBUTING.en.md](CONTRIBUTING.en.md) / [CONTRIBUTING.md](CONTRIBUTING.md) — naming, hard SVG rules and quality gates
- [DEPLOY.en.md](DEPLOY.en.md) / [DEPLOY.md](DEPLOY.md) — GitHub Pages deployment and post-publish checks
- [SECURITY.en.md](SECURITY.en.md) / [SECURITY.md](SECURITY.md) — private vulnerability reporting
- [CHANGELOG.en.md](CHANGELOG.en.md) / [CHANGELOG.md](CHANGELOG.md) — date-based change log
- [CITATION.cff](CITATION.cff) — citation metadata; [NOTICE.en.md](NOTICE.en.md) / [NOTICE](NOTICE) — licensing and AI notice
