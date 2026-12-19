# Change log

> Language: English · [中文](CHANGELOG.md)

This file records notable changes by date, not by release batch.

## 2026-12-16

- Completed the repository-wide review fixes: unified display names, descriptions and root metadata for 2830 assets, expanded short descriptions and removed keyword residue; added gates for globally unique display names, description language and SVG/manifest consistency.
- Reworked the license files into the standard MIT text, moved scope notes into `LICENSE.md`, and restored MIT detection on GitHub.
- Added a QA workflow covering assets, site, docs, bilingual variants and gallery tests; adjusted the CI dependency to a Node 20 compatible jsdom.
- Published per-category SPEC files and deployment docs on the site, validated published doc links, and clarified whole-repository versus lean-artifact sizes in the deployment guide.

## 2026-12-14

- Rebuilt the gallery through the generator: search, filters, favorites, batch download, command palette and light/dark themes.
- Full asset repair: fixed scientific and visual issues library-wide and strengthened naming, licensing, type-size, overlap, overflow and renderability gates.
- Documentation system refactor: README, README-SERIES, 12 category SPECs, CONTRIBUTING, DEPLOY, NOTICE and CITATION are generated from one source with matching Chinese/English structure.
- Removed repository-level release identifiers and Git tags.

## Related documents

- [README.en.md](README.en.md) / [README.md](README.md) — overview, quick start and the 12-category table
- [README-SERIES.en.md](README-SERIES.en.md) / [README-SERIES.md](README-SERIES.md) — the five visual series and three formats
- Per-category SPEC: `assets/01..12-*/SPEC.md` and `SPEC.en.md`
- [CONTRIBUTING.en.md](CONTRIBUTING.en.md) / [CONTRIBUTING.md](CONTRIBUTING.md) — naming, hard SVG rules and quality gates
- [DEPLOY.en.md](DEPLOY.en.md) / [DEPLOY.md](DEPLOY.md) — GitHub Pages deployment and post-publish checks
- [SECURITY.en.md](SECURITY.en.md) / [SECURITY.md](SECURITY.md) — private vulnerability reporting
- [CHANGELOG.en.md](CHANGELOG.en.md) / [CHANGELOG.md](CHANGELOG.md) — date-based change log
- [CITATION.cff](CITATION.cff) — citation metadata; [NOTICE.en.md](NOTICE.en.md) / [NOTICE](NOTICE) — licensing and AI notice
