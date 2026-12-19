# 10 · Figure Elements

**图版构件** · 325 assets · 7 subfolders

> Language: English · [中文](SPEC.md) · [Back to README](../../README.en.md)

## Scope

Covers figure elements: scale reference, figure layout, arrows & connectors, geometry & math, tables & frames, labels & tags, flow connectors. Use: generic building blocks for publication figures — scale bars, legends, panel skeletons, error bars. The pure-text math symbols in `geometry-math` (049–058: Σ, ∫, ∂, ∇, ∞, √, ∝, ≤, etc.) rely on math fonts and declare a fallback chain of `Cambria Math / STIX Two Math / DejaVu Serif`; when embedding in software lacking these fonts, prefer the outline version or embed the font first.

## Subfolders

| Subfolder | Chinese name | Name | Assets |
|---|---|---|---|
| `scale-reference` | 比例与尺度参照 | Scale Reference | 13 |
| `figure-layout` | 图版布局 | Figure Layout | 85 |
| `arrows-connectors` | 箭头与连接件 | Arrows & Connectors | 56 |
| `geometry-math` | 几何与数学 | Geometry & Math | 60 |
| `tables-frames` | 表格与框线 | Tables & Frames | 60 |
| `labels-tags` | 标签与标牌 | Labels & Tags | 33 |
| `connectors` | 流程连接符 | Flow Connectors | 18 |
| **Total** | | | **325** |

## Series and formats

| series | Name | Assets | Share |
|---|---|---|---|
| `classic` | Classic scientific illustration | 0 | 0% |
| `atlas` | Microbe atlas | 98 | 30.2% |
| `icon24` | 24×24 line icons | 18 | 5.5% |
| `primitives` | General scientific primitives | 176 | 54.2% |
| `labflow` | Lab workflow & equipment | 33 | 10.2% |

| format | Meaning | Assets | Share |
|---|---|---|---|
| `illustration` | Illustration | 33 | 10.2% |
| `diagram` | Diagram / chart | 274 | 84.3% |
| `icon` | Icon (currentColor, re-tintable) | 18 | 5.5% |

## Specs and conventions

- **Naming**: Chinese originals `NNN-slug.svg`, English variants `NNN-slug.en.svg`; three-digit numbers run from 001 consecutively within the subfolder, and slugs are globally unique lowercase ASCII kebab-case.
- **Markup**: single-file SVG with no scripts, no external references and no embedded bitmaps; colors are literal hex only.
- **Fonts**: Chinese text `'PingFang SC','Microsoft YaHei','Noto Sans CJK SC',sans-serif`; English variants `Inter,Helvetica,Arial,sans-serif`.
- **License**: CC BY 4.0, embedded as `data-license="CC-BY-4.0"` and `data-copyright="ZengZichao"`; entry metadata lives in this folder's `manifest.json`.
- **Index**: library index in [`assets/manifest.json`](../../assets/manifest.json); category index in [`manifest.json`](manifest.json).

Previous: [09 Safety & Signage](../09-safety-signage/SPEC.en.md) · Next: [11 Diagrams, Flows & Charts](../11-diagrams-charts/SPEC.en.md)

## Related documents

- [README.en.md](../../README.en.md) / [README.md](../../README.md) — overview, quick start and the 12-category table
- [README-SERIES.en.md](../../README-SERIES.en.md) / [README-SERIES.md](../../README-SERIES.md) — the five visual series and three formats
- Per-category SPEC: `SPEC.md` / `SPEC.en.md` in the same folder
- [CONTRIBUTING.en.md](../../CONTRIBUTING.en.md) / [CONTRIBUTING.md](../../CONTRIBUTING.md) — naming, hard SVG rules and quality gates
- [DEPLOY.en.md](../../DEPLOY.en.md) / [DEPLOY.md](../../DEPLOY.md) — GitHub Pages deployment and post-publish checks
- [SECURITY.en.md](../../SECURITY.en.md) / [SECURITY.md](../../SECURITY.md) — private vulnerability reporting
- [CHANGELOG.en.md](../../CHANGELOG.en.md) / [CHANGELOG.md](../../CHANGELOG.md) — date-based change log
- [CITATION.cff](../../CITATION.cff) — citation metadata; [NOTICE.en.md](../../NOTICE.en.md) / [NOTICE](../../NOTICE) — licensing and AI notice
