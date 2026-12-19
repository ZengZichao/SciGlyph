# Security Policy

> Language: English · [中文](SECURITY.md)

## Reporting a vulnerability

Please use GitHub Security Advisories for private reporting. Do not disclose unfixed issues through public issues, pull requests or discussions:

1. Open <https://github.com/ZengZichao/SciGlyph/security/advisories>;
2. Choose **Report a vulnerability**;
3. Describe the affected paths, reproduction steps, impact and suggested fix (if any) in the private advisory.

This repository does not collect vulnerability reports by email.

## Scope

- **Assets and gallery**: SVG script injection, external references, embedded bitmaps, deceptive content or misleading scientific representation.
- **Tooling**: path traversal, arbitrary file writes, command execution and publishing-pipeline issues under `tools/**`.
- **Third-party dependencies**: state the package name and affected range, and report upstream first where applicable.

## Process

Maintainers will triage and assess the report in the private advisory, coordinate a fix and disclosure timeline, and publish details after the fix is merged.

## Related documents

- [README.en.md](README.en.md) / [README.md](README.md) — overview, quick start and the 12-category table
- [README-SERIES.en.md](README-SERIES.en.md) / [README-SERIES.md](README-SERIES.md) — the five visual series and three formats
- Per-category SPEC: `assets/01..12-*/SPEC.md` and `SPEC.en.md`
- [CONTRIBUTING.en.md](CONTRIBUTING.en.md) / [CONTRIBUTING.md](CONTRIBUTING.md) — naming, hard SVG rules and quality gates
- [DEPLOY.en.md](DEPLOY.en.md) / [DEPLOY.md](DEPLOY.md) — GitHub Pages deployment and post-publish checks
- [SECURITY.en.md](SECURITY.en.md) / [SECURITY.md](SECURITY.md) — private vulnerability reporting
- [CHANGELOG.en.md](CHANGELOG.en.md) / [CHANGELOG.md](CHANGELOG.md) — date-based change log
- [CITATION.cff](CITATION.cff) — citation metadata; [NOTICE.en.md](NOTICE.en.md) / [NOTICE](NOTICE) — licensing and AI notice
