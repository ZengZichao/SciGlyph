# 12 · Icons & UI

**通用图标与 UI** · 98 assets · 1 subfolders

> Language: English · [中文](SPEC.md) · [Back to README](../../README.en.md)

## Scope

Covers general icons and UI: line icons and solid icons. All sit on a 24×24 grid with stroke widths 0.75/1/1.5; the primary ink uses `currentColor` so icons follow the surrounding text color, for UI and small in-figure use.

## Subfolders

| Subfolder | Chinese name | Name | Assets |
|---|---|---|---|
| `icons-ui` | 图标 | Icons | 98 |
| **Total** | | | **98** |

## Series and formats

| series | Name | Assets | Share |
|---|---|---|---|
| `classic` | Classic scientific illustration | 0 | 0% |
| `atlas` | Microbe atlas | 0 | 0% |
| `icon24` | 24×24 line icons | 0 | 0% |
| `primitives` | General scientific primitives | 68 | 69.4% |
| `labflow` | Lab workflow & equipment | 30 | 30.6% |

| format | Meaning | Assets | Share |
|---|---|---|---|
| `illustration` | Illustration | 0 | 0% |
| `diagram` | Diagram / chart | 0 | 0% |
| `icon` | Icon (currentColor, re-tintable) | 98 | 100.0% |

## Specs and conventions

- **Naming**: Chinese originals `NNN-slug.svg`, English variants `NNN-slug.en.svg`; three-digit numbers run from 001 consecutively within the subfolder, and slugs are globally unique lowercase ASCII kebab-case.
- **Markup**: single-file SVG with no scripts, no external references and no embedded bitmaps; colors are literal hex only.
- **Fonts**: Chinese text `'PingFang SC','Microsoft YaHei','Noto Sans CJK SC',sans-serif`; English variants `Inter,Helvetica,Arial,sans-serif`.
- **License**: CC BY 4.0, embedded as `data-license="CC-BY-4.0"` and `data-copyright="ZengZichao"`; entry metadata lives in this folder's `manifest.json`.
- **Index**: library index in [`assets/manifest.json`](../../assets/manifest.json); category index in [`manifest.json`](manifest.json).

Previous: [11 Diagrams, Flows & Charts](../11-diagrams-charts/SPEC.en.md)

## Related documents

- [README.en.md](../../README.en.md) / [README.md](../../README.md) — overview, quick start and the 12-category table
- [README-SERIES.en.md](../../README-SERIES.en.md) / [README-SERIES.md](../../README-SERIES.md) — the five visual series and three formats
- Per-category SPEC: `SPEC.md` / `SPEC.en.md` in the same folder
- [CONTRIBUTING.en.md](../../CONTRIBUTING.en.md) / [CONTRIBUTING.md](../../CONTRIBUTING.md) — naming, hard SVG rules and quality gates
- [DEPLOY.en.md](../../DEPLOY.en.md) / [DEPLOY.md](../../DEPLOY.md) — GitHub Pages deployment and post-publish checks
- [CITATION.cff](../../CITATION.cff) — citation metadata; [NOTICE.en.md](../../NOTICE.en.md) / [NOTICE](../../NOTICE) — licensing and AI notice
