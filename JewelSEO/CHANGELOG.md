# JewelSEO Changelog

All notable changes to JewelSEO will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

---

## [1.1.0] — 2026-02-24

### Added
- `jewelseo-visual` sub-skill — real browser screenshots via Playwright at 5 viewports (desktop 1920×1080, laptop 1366×768, tablet 768×1024, mobile 375×812, mobile-small 320×568)
- `agents/jewelseo-visual.md` — parallel subagent for visual analysis (8 check categories)
- `jewelseo/references/jewelry-visual-standards.md` — benchmarks from Tiffany, Cartier, Brilliant Earth, Blue Nile, Mejuri, Pandora, and Birks
- `scripts/capture_screenshots.py` — Playwright screenshot capture with popup/cookie handling and load timeline (1s/3s/5s)
- `scripts/analyze_visual.py` — color extraction, WCAG contrast ratios, CLS pixel-diff detection, image dimension verification
- `requirements.txt` — Python dependency manifest (playwright, Pillow, numpy)
- `docs/MCP-INTEGRATION.md` — MCP server setup guide
- `docs/TROUBLESHOOTING.md` — common issues and solutions

### Changed
- Full audit agent count: 10 → 11 (jewelseo-visual added as Agent 11)
- Scoring updated to 12-category model with Visual Design & UX at 8% weight
- Dual scoring formula: with Playwright (12 categories) and without (redistributed 11 categories)
- `jewelseo-audit/SKILL.md` updated to reflect 11 agents and new scoring weights
- `jewelseo/SKILL.md` updated with `visual` command routing
- README.md reframed as universal tool (not Canada/Shopify-only)
- All dates updated from 2025 → 2026

### Fixed
- Unicode UnicodeEncodeError on Windows CP1252 (✓/✗ → [OK]/[X] in analyze_visual.py)

### Architecture
- Graceful degradation: jewelseo-visual returns `status: "skipped"` if Playwright not installed
- Visual score redistributed proportionally when Playwright unavailable
- Screenshots saved to `screenshots/[domain]/` with manifest.json

---

## [1.0.0] — 2026-01-15

### Added
- Main orchestrator (`jewelseo/SKILL.md`) with full routing logic
- Auto-detection of jewelry store type (9 types)
- Auto-detection of e-commerce platform (Shopify, WooCommerce, BigCommerce, Magento, Squarespace, Wix, Custom)
- 18 specialized sub-skills:
  - `jewelseo-audit` — Full parallel site audit
  - `jewelseo-product` — Product page deep analysis
  - `jewelseo-schema` — Schema markup audit & generation
  - `jewelseo-images` — Image optimization analysis
  - `jewelseo-shopify` — Shopify-specific SEO
  - `jewelseo-local` — Local SEO & GBP optimization
  - `jewelseo-content` — Content & E-E-A-T analysis
  - `jewelseo-technical` — Technical SEO & Core Web Vitals
  - `jewelseo-geo` — AI search / GEO optimization
  - `jewelseo-competitor` — Competitor analysis
  - `jewelseo-sitemap` — Sitemap analysis & generation
  - `jewelseo-trust` — Trust & security audit
  - `jewelseo-social` — Social media SEO
  - `jewelseo-plan` — Strategic 30/60/90 day SEO planning
  - `jewelseo-suppliers` — Supplier feed SEO
  - `jewelseo-accessibility` — WCAG 2.1 AA / AODA compliance
  - `jewelseo-backlinks` — Off-page SEO & link building
  - `jewelseo-international` — Multi-language & hreflang
- 10 parallel subagents for full audit execution
- 20 reference files with real jewelry industry data
- 12 store-type templates
- Install/uninstall scripts for Windows (PowerShell) and Unix/macOS (bash)
- Complete documentation suite

### Architecture
- RAG pattern for reference files (loaded on-demand)
- Jewelry SEO Health Score (0-100) with weighted categories
- Severity color system: 🔴 Critical | 🟠 High | 🟡 Warning | 🟢 Good | ⭐ Excellent
- 5-output audit: FULL-AUDIT-REPORT.md, ACTION-PLAN.md, SCHEMA-GENERATED.json, COMPETITOR-SNAPSHOT.md, plus Executive Summary

---

## Future Roadmap

### [1.2.0] — Planned
- Batch audit for up to 100 product pages
- Email report generation
- Integration with Shopify Metafields for schema storage
- French-language audit capability (full bilingual analysis)

---

*JewelSEO is maintained by Pulpo (Rochdi, Edmonton, Alberta, Canada)*
