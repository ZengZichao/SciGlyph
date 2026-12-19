# Five visual series

**Every asset carries a `series` (visual style) and a `format` (asset type) field in the manifests, and the gallery can filter on both.** This page defines the five series, their distribution and when to use each.

> Language: English · [中文](README-SERIES.md)

## Contents

- [The five series](#the-five-series)
- [Series by category](#series-by-category)
- [Three formats](#three-formats)
- [How to choose](#how-to-choose)
- [Fields and gates](#fields-and-gates)
- [Related documents](#related-documents)

## The five series

| series | Name | Positioning | Assets | Share |
|---|---|---|---|---|
| `classic` | Classic scientific illustration | Clean line work with flat low-saturation fills, for textbooks and review figures. | 174 | 6.1% |
| `atlas` | Microbe atlas | Atlas-level detail: leader-line labels, scale bars, color-blind-safe semantic colors. | 947 | 33.5% |
| `icon24` | 24×24 line icons | Uniform grid and stroke, ideal for UI and small in-figure use. | 504 | 17.8% |
| `primitives` | General scientific primitives | Cross-discipline building blocks: arrows, chart skeletons, circuit and flow symbols. | 576 | 20.4% |
| `labflow` | Lab workflow & equipment | Equipment block diagrams, workflow nodes and safety signage with readable flow direction. | 629 | 22.2% |

## Series by category

| Category | classic | atlas | icon24 | primitives | labflow | Total |
|---|---|---|---|---|---|---|
| [01 Cells & Microbes](assets/01-cells-microbes/SPEC.en.md) | 66 | 196 | 0 | 33 | 0 | 295 |
| [02 Genetics & Omics](assets/02-genetics-omics/SPEC.en.md) | 4 | 202 | 0 | 27 | 0 | 233 |
| [03 Metabolism & Physiological Phenotype](assets/03-metabolism-phenotype/SPEC.en.md) | 38 | 65 | 0 | 2 | 0 | 105 |
| [04 Phylogeny & Evolution](assets/04-phylogeny-evolution/SPEC.en.md) | 32 | 169 | 0 | 0 | 0 | 201 |
| [05 Ecology, Habitats & Applications](assets/05-ecology-biotech/SPEC.en.md) | 24 | 87 | 0 | 10 | 0 | 121 |
| [06 Lab Methods & Workflows](assets/06-lab-methods/SPEC.en.md) | 10 | 130 | 0 | 0 | 0 | 140 |
| [07 Glassware, Consumables & General Labware](assets/07-glassware-consumables/SPEC.en.md) | 0 | 0 | 89 | 47 | 108 | 244 |
| [08 Instruments & Apparatus](assets/08-instruments-apparatus/SPEC.en.md) | 0 | 0 | 200 | 17 | 223 | 440 |
| [09 Safety & Signage](assets/09-safety-signage/SPEC.en.md) | 0 | 0 | 57 | 0 | 134 | 191 |
| [10 Figure Elements](assets/10-figure-elements/SPEC.en.md) | 0 | 98 | 18 | 176 | 33 | 325 |
| [11 Diagrams, Flows & Charts](assets/11-diagrams-charts/SPEC.en.md) | 0 | 0 | 42 | 264 | 131 | 437 |
| [12 Icons & UI](assets/12-icons-ui/SPEC.en.md) | 0 | 0 | 98 | 0 | 0 | 98 |
| **Total** | 174 | 947 | 504 | 576 | 629 | **2830** |

## Three formats

| format | Meaning | Assets | Share |
|---|---|---|---|
| `illustration` | Illustration | 1102 | 38.9% |
| `diagram` | Diagram / chart | 1224 | 43.3% |
| `icon` | Icon (currentColor, re-tintable) | 504 | 17.8% |

## How to choose

- **Textbook / review body figures** → `classic`: clean line work and flat low-saturation fills that survive scaling and greyscale printing.
- **Species morphology / leader-line labels** → `atlas`: scale bars and labelled callouts; the largest series in the library.
- **UI / legends / small sizes** → `icon24`: 24×24 grid, uniform stroke, `currentColor` re-tinting.
- **Arrows / chart skeletons / circuit and flow symbols** → `primitives`: cross-discipline building blocks.
- **Equipment diagrams / lab workflows / safety signage** → `labflow`: readable flow direction and warning semantics.
- Do not mix styles inside one panel; when combining illustrations and icons, keep stroke width and minimum type size consistent (see [CONTRIBUTING.en.md](CONTRIBUTING.en.md)).

## Fields and gates

- Legend fields: `series_legend` and `format_legend` in `assets/manifest.json`; every item entry carries `series` and `format`.
- Allowed values: series ∈ {`classic`, `atlas`, `icon24`, `primitives`, `labflow`}; format ∈ {`illustration`, `diagram`, `icon`}.
- `tools/check_repo.py` rejects out-of-range values; the gallery filters on both dimensions and searches zh/en names and tags.

## Related documents

- [README.en.md](README.en.md) / [README.md](README.md) — overview, quick start and the 12-category table
- [README-SERIES.en.md](README-SERIES.en.md) / [README-SERIES.md](README-SERIES.md) — the five visual series and three formats
- Per-category SPEC: `assets/01..12-*/SPEC.md` and `SPEC.en.md`
- [CONTRIBUTING.en.md](CONTRIBUTING.en.md) / [CONTRIBUTING.md](CONTRIBUTING.md) — naming, hard SVG rules and quality gates
- [DEPLOY.en.md](DEPLOY.en.md) / [DEPLOY.md](DEPLOY.md) — GitHub Pages deployment and post-publish checks
- [SECURITY.en.md](SECURITY.en.md) / [SECURITY.md](SECURITY.md) — private vulnerability reporting
- [CHANGELOG.en.md](CHANGELOG.en.md) / [CHANGELOG.md](CHANGELOG.md) — date-based change log
- [CITATION.cff](CITATION.cff) — citation metadata; [NOTICE.en.md](NOTICE.en.md) / [NOTICE](NOTICE) — licensing and AI notice
