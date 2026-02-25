# JewelSEO — Full Site Audit

**Sub-Skill:** jewelseo-audit
**Trigger:** `/jewelseo audit <url>`
**Agents:** Spawns 11 parallel subagents (10 core + 1 visual if Playwright available)
**Output:** FULL-AUDIT-REPORT.md, ACTION-PLAN.md, SCHEMA-GENERATED.json, COMPETITOR-SNAPSHOT.md, VISUAL-REPORT.md (if Playwright available)

---

## OVERVIEW

The full audit sub-skill coordinates all 11 parallel subagents to produce a comprehensive jewelry SEO health report. This is the flagship command of JewelSEO and provides the most complete picture of a jewelry website's SEO health — including real visual screenshots when Playwright is installed.

**Estimated Runtime:** 3-7 minutes depending on site size
**Pages Analyzed:** Up to 500 pages (homepage + up to 50 product pages + collection pages + key content pages)

---

## EXECUTION FLOW

### Phase 1 — Site Discovery (Before Spawning Agents)

1. **Fetch homepage** and extract:
   - Platform detection signals (Shopify, WooCommerce, etc.)
   - Store type signals (fine jewelry, bridal, custom, etc.)
   - Primary navigation structure
   - Sitemap location (check /sitemap.xml, /sitemap_index.xml)
   - robots.txt location and content
   - Page count estimate

2. **Identify key page types** to audit:
   - Homepage
   - Category/collection pages (up to 5)
   - Product pages (up to 20 — sample from each category)
   - Blog/educational content pages (up to 5)
   - About page
   - Contact page
   - Services pages (repair, custom design, appraisal)
   - FAQ page

3. **Record baseline data:**
   - Server response time (TTFB)
   - SSL certificate validity
   - HTTP status codes for key pages
   - robots.txt rules
   - Sitemap URL

### Phase 2 — Parallel Agent Execution

Spawn all 11 agents simultaneously with the discovered data:

```
AGENT 1:  jewelseo-technical     → Technical SEO analysis
AGENT 2:  jewelseo-content       → Content & E-E-A-T review
AGENT 3:  jewelseo-schema        → Schema markup audit
AGENT 4:  jewelseo-images        → Image optimization check
AGENT 5:  jewelseo-platform      → Platform-specific checks
AGENT 6:  jewelseo-local         → Local SEO analysis
AGENT 7:  jewelseo-trust         → Trust & security review
AGENT 8:  jewelseo-geo           → AI/GEO visibility check
AGENT 9:  jewelseo-accessibility → Accessibility compliance
AGENT 10: jewelseo-backlinks     → Off-page SEO analysis
AGENT 11: jewelseo-visual        → Visual screenshot analysis (skips gracefully if Playwright unavailable)
```

**Note on Agent 11:** jewelseo-visual requires Playwright to be installed. If unavailable, it returns a skip status and the overall score is calculated from the remaining 10 agents without the Visual Design category. The audit report will note that visual analysis was skipped and provide install instructions.

Each agent receives:
- The target URL
- Detected platform
- Detected store type
- List of pages to analyze
- robots.txt content

### Phase 3 — Score Calculation

Collect results from all agents and calculate the **Jewelry SEO Health Score**:

| Category | Weight | Agent |
|---|---|---|
| Product Pages & Schema | 16% | jewelseo-schema |
| Technical SEO | 14% | jewelseo-technical |
| Content Quality & E-E-A-T | 13% | jewelseo-content |
| Image Optimization | 11% | jewelseo-images |
| Visual Design & UX | 8% | jewelseo-visual |
| Local SEO | 9% | jewelseo-local |
| AI/GEO Visibility | 7% | jewelseo-geo |
| Trust & Security | 7% | jewelseo-trust |
| Accessibility | 5% | jewelseo-accessibility |
| Backlinks & Off-Page | 5% | jewelseo-backlinks |
| Platform-Specific | 3% | jewelseo-platform |
| Social SEO | 2% | jewelseo-content (social signals) |

**Score Formula (with Visual):**
```
Total = (Schema_score × 0.16) + (Technical_score × 0.14) +
        (Content_score × 0.13) + (Images_score × 0.11) +
        (Visual_score × 0.08) + (Local_score × 0.09) +
        (GEO_score × 0.07) + (Trust_score × 0.07) +
        (Accessibility_score × 0.05) + (Backlinks_score × 0.05) +
        (Platform_score × 0.03) + (Social_score × 0.02)
```

**Score Formula (without Visual — Playwright not installed):**
Redistribute the 8% Visual weight proportionally across remaining categories:
```
Total = (Schema_score × 0.174) + (Technical_score × 0.152) +
        (Content_score × 0.141) + (Images_score × 0.120) +
        (Local_score × 0.098) + (GEO_score × 0.076) +
        (Trust_score × 0.076) + (Accessibility_score × 0.054) +
        (Backlinks_score × 0.054) + (Platform_score × 0.033) +
        (Social_score × 0.022)
```

**Grade Scale:**
- 90-100: A+ (Jewelry SEO Excellence)
- 85-89: A
- 80-84: B+
- 75-79: B
- 70-74: C+
- 65-69: C
- 60-64: D+
- 55-59: D
- Below 55: F (Critical)

### Phase 4 — Report Generation

Generate all output files.

---

## OUTPUT FILES

### FULL-AUDIT-REPORT.md

```markdown
# 💎 JewelSEO Full Audit Report
**Site:** [URL]
**Date:** [DATE]
**Store Type:** [Detected Type]
**Platform:** [Detected Platform]
**Audited by:** JewelSEO v1.1.0

---

## Executive Summary
[5 lines, plain English, no jargon — a store owner should understand this instantly]

---

## Overall Health Score

Overall Score: [XX]/100 ([Grade])
[████████████████████░░░░░░░░░░] [XX]%

| Category | Score | Grade |
|---|---|---|
| Product Pages & Schema | [XX]/100 | [X] |
| Technical SEO | [XX]/100 | [X] |
| Content Quality & E-E-A-T | [XX]/100 | [X] |
| Image Optimization | [XX]/100 | [X] |
| Visual Design & UX | [XX]/100 | [X] |
| Local SEO | [XX]/100 | [X] |
| AI/GEO Visibility | [XX]/100 | [X] |
| Trust & Security | [XX]/100 | [X] |
| Accessibility | [XX]/100 | [X] |
| Backlinks & Off-Page | [XX]/100 | [X] |
| Platform-Specific | [XX]/100 | [X] |
| Social SEO | [XX]/100 | [X] |

---

## 🔴 Critical Issues (Fix Immediately)
[List all critical findings with specific fixes]

## 🟠 High Priority Issues (Fix This Week)
[List all high priority findings]

## 🟡 Warnings (Fix This Month)
[List all warnings]

## 🟢 Passing Checks
[List what is working well]

## ⭐ Excellent Implementations
[Highlight best practices already in place]

---

## Detailed Findings by Category
[Full category-by-category breakdown from each agent]

---

## Top Competitors Found
[3 competitors identified during audit]
```

### ACTION-PLAN.md

```markdown
# 💎 JewelSEO Action Plan
**Site:** [URL]
**Generated:** [DATE]

---

## 🔴 CRITICAL — Fix Today (Estimated Total Time: Xh)

| # | Issue | Impact | Effort | Time Est |
|---|---|---|---|---|
| 1 | [Issue] | High | Easy | 30 min |
...

## 🟠 HIGH PRIORITY — Fix This Week

## 🟡 MEDIUM — Fix This Month

## 🔵 LOW — Backlog

---

## Implementation Quick-Start

### Fix #1: [Most Critical Issue]
**What:** [Description]
**Why it matters:** [Impact on SEO/revenue]
**How to fix:**
[Step-by-step instructions with code examples]

[Repeat for each critical/high priority fix]
```

### SCHEMA-GENERATED.json

Complete JSON-LD schemas for the site:
- Product schema (for main product page analyzed)
- LocalBusiness/JewelryStore schema
- Organization schema
- FAQPage schema (if FAQ content exists)
- BreadcrumbList schema

### COMPETITOR-SNAPSHOT.md

Quick comparison table with top 3 competitors found in Google search results for the site's primary keywords.

---

## QUICK AUDIT MODE (`/jewelseo quick <url>`)

Condensed version — runs in under 2 minutes:

1. Fetch only homepage and one product page
2. Run only 5 quick checks:
   - HTTPS enabled?
   - Product schema present?
   - Page speed acceptable?
   - Title/meta description optimized?
   - Mobile responsive?
3. Output top 5 critical issues as a brief card:

```
╔══════════════════════════════════════════╗
║  💎 JewelSEO Quick Audit — [URL]        ║
╠══════════════════════════════════════════╣
║  Score: [XX]/100 ([Grade])              ║
╠══════════════════════════════════════════╣
║  🔴 #1: [Critical issue]               ║
║  🟠 #2: [High priority issue]          ║
║  🟠 #3: [High priority issue]          ║
║  🟡 #4: [Warning]                      ║
║  🟡 #5: [Warning]                      ║
╠══════════════════════════════════════════╣
║  Run /jewelseo audit for full report   ║
╚══════════════════════════════════════════╝
```

---

## COMPARE MODE (`/jewelseo compare <url1> <url2>`)

Run parallel focused audits on both sites. Output:

```markdown
# 💎 JewelSEO Site Comparison

| Category | [Site 1] | [Site 2] | Winner |
|---|---|---|---|
| Overall Score | XX/100 | XX/100 | 🏆 [Site X] |
| Technical SEO | XX/100 | XX/100 | 🏆 [Site X] |
| Schema Markup | XX/100 | XX/100 | 🏆 [Site X] |
| Content Quality | XX/100 | XX/100 | 🏆 [Site X] |
| Image Optimization | XX/100 | XX/100 | 🏆 [Site X] |
| Trust Signals | XX/100 | XX/100 | 🏆 [Site X] |
| Local SEO | XX/100 | XX/100 | 🏆 [Site X] |

## What [Site 1] Does Better
[Specific advantages]

## What [Site 2] Does Better
[Specific advantages]

## Recommendations
[What strategies to adopt from the stronger site]
```

---

*JewelSEO v1.1.0 — jewelseo-audit sub-skill*
