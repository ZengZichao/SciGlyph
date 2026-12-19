# SciGlyph — Scientific Illustration SVG Library

**A scientific SVG asset library ready for publication figures.** 2830 base assets organized into 12 discipline categories, covering three formats (illustration / diagram / icon), plus 260 `.en.svg` English-text variants. Pure static SVG — browse offline with zero dependencies.

> ⚠️ **AI-generated notice**: every asset in this library was generated with the assistance of AI models, followed by human review and automated QA checks. Errors may still remain — **before formal use (especially publication), verify the scientific accuracy of each figure against authoritative sources.**

## Contents

- [Quick start](#quick-start)
- [Preview](#preview)
- [12 categories](#12-categories)
- [Conventions](#conventions)
- [Quality & build](#quality--build)
- [Layout](#layout)
- [Docs & license](#docs--license)

## Quick start

1. **Browse**: open `index.html` from the repo root — search, filter by category/series/format, and switch zh/en and light/dark, all offline.
2. **Use an asset**: drop any SVG from `assets/` into Illustrator, Inkscape, Figma or Office. Icons use `currentColor`, so they re-tint with the surrounding text.
3. **Validate**: after adding or editing assets, run `python3 tools/check_repo.py` — structure, naming, licensing and rendering issues are caught in one pass.

## Preview

![Overview](preview/sciglyph-overview.png)

*Overview: asset distribution across the 12 categories.*

![Five visual series](preview/sciglyph-series.png)

*Five visual series: classic / atlas / icon24 / primitives / labflow.*

![Glassware, instruments and safety](preview/sciglyph-lab.png)

*Glassware, instruments and safety signage.*

![Figure elements, charts and icons](preview/sciglyph-figures.png)

*Figure elements, charts and icons.*

## 12 categories

| ID | Category | Assets |
|---|---|---|
| 01-cells-microbes | Cells & Microbes: Morphology and Structure | 295 |
| 02-genetics-omics | Genetics & Omics | 233 |
| 03-metabolism-phenotype | Metabolism & Physiological Phenotype | 105 |
| 04-phylogeny-evolution | Phylogeny & Evolution | 201 |
| 05-ecology-biotech | Ecology, Habitats & Applications | 121 |
| 06-lab-methods | Lab Methods & Workflows | 140 |
| 07-glassware-consumables | Glassware, Consumables & General Labware | 244 |
| 08-instruments-apparatus | Instruments & Apparatus | 440 |
| 09-safety-signage | Safety & Signage | 191 |
| 10-figure-elements | Figure Elements | 325 |
| 11-diagrams-charts | Diagrams, Flows & Charts | 437 |
| 12-icons-ui | Icons & UI | 98 |
| | **Total** | **2830** |

Format mix: illustration 1102 · diagram 1224 · icon 504.

## Conventions

- **Naming**: Chinese originals use `NNN-slug.svg`; English variants add `.en.svg` to the same stem. Numbers are sequential; slugs are globally unique lowercase ASCII kebab-case.
- **Bilingual**: every asset with rendered Chinese text ships with an `.en.svg` variant.
- **Markup**: no scripts, no external references, no embedded bitmaps; literal hex colors; Chinese text uses a CJK-fallback font stack.
- **License metadata**: each file embeds `data-license="CC-BY-4.0" data-copyright="ZengZichao"`; every manifest entry includes license / license_uri / attribution.
- **Index**: `assets/manifest.json` is the library index, listing categories, subfolders, counts, series/format and licensing.

## Quality & build

| Command | Purpose |
|---|---|
| `python3 tools/check_repo.py` | Asset gate: structure, naming, manifest, SVG safety, licensing, font stacks, minimum type size, zero label overlap, no text overflow, renderability, safety-symbol symmetry, zh/en pairing |
| `python3 tools/check_site.py` | Gallery consistency: inline data in `index.html` matches `assets/` and manifests one-to-one, and the page is self-contained |
| `python3 tools/reorg/docs_gen.py` | Generate all documentation (README / README-SERIES / 12×SPEC / CONTRIBUTING / DEPLOY / NOTICE / SECURITY / CHANGELOG / CITATION); do not edit the output by hand |

> Rendering previews additionally needs the packages in `requirements-dev.txt` (cairosvg, Pillow), then run `npm run previews` (optional tools under `tools/optional/`); gallery interaction tests need Node ≥ 18 and jsdom.

## Layout

```
SciGlyph/
├── index.html               # single-file gallery (search/filter/zh-en/light-dark)
├── assets/                  # 12 discipline categories
│   ├── manifest.json        # library index (categories, counts, series/format, licensing)
│   └── 01..12-*/            # per category: manifest.json + SPEC.md/.en.md + subfolder assets
├── preview/                 # consolidated preview images (sciglyph-*.png)
├── tools/                   # QA, build and docs generation
│   ├── check_repo.py        # asset gate
│   ├── check_site.py        # gallery/asset consistency
│   ├── optional/            # optional rendering tools (thumbnails and previews)
│   └── reorg/               # gallery and docs generation tools
├── README.md / README.en.md / README-SERIES.md / README-SERIES.en.md
├── CONTRIBUTING.md / CONTRIBUTING.en.md / DEPLOY.md / DEPLOY.en.md
├── SECURITY.md / SECURITY.en.md / CHANGELOG.md / CHANGELOG.en.md
├── CITATION.cff / NOTICE / NOTICE.en.md
└── LICENSE (MIT) / LICENSE-ASSETS (CC BY 4.0) / LICENSE.md (license overview)
```

## Docs & license

| Document | Scope |
|---|---|
| [README.en.md](README.en.md) / [README.md](README.md) | Overview, quick start and library-wide statistics (this page) |
| [README-SERIES.en.md](README-SERIES.en.md) / [README-SERIES.md](README-SERIES.md) | Definitions and distribution of the five visual series and three formats |
| [assets/01-cells-microbes/SPEC.en.md](assets/01-cells-microbes/SPEC.en.md) (12 files) / `SPEC.md` | Per-category subfolders, series/format distribution and scientific conventions |
| [CONTRIBUTING.en.md](CONTRIBUTING.en.md) / [CONTRIBUTING.md](CONTRIBUTING.md) | Environment, naming rules, hard SVG requirements and quality gates |
| [DEPLOY.en.md](DEPLOY.en.md) / [DEPLOY.md](DEPLOY.md) | GitHub Pages deployment, pre-publish checks and size limits |
| [SECURITY.en.md](SECURITY.en.md) / [SECURITY.md](SECURITY.md) | Private vulnerability reporting channel and process |
| [CHANGELOG.en.md](CHANGELOG.en.md) / [CHANGELOG.md](CHANGELOG.md) | Date-based record of notable changes |
| [CITATION.cff](CITATION.cff) | Machine-readable citation metadata (GitHub sidebar citation) |
| [NOTICE.en.md](NOTICE.en.md) / [NOTICE](NOTICE) | Licensing, attribution, AI-generated notice and safety-signage disclaimer |
| [LICENSE.md](LICENSE.md) · [LICENSE](LICENSE) · [LICENSE-ASSETS](LICENSE-ASSETS) | License overview, full MIT text, full CC BY 4.0 text |

All documents above are generated by `python3 tools/reorg/docs_gen.py` from the same data; do not edit the output by hand.
