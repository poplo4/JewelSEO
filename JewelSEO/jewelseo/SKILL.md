# JewelSEO — Main Orchestrator

**Version:** 1.1.0
**Author:** Pulpo (Rochdi, Edmonton, Alberta, Canada)
**License:** MIT
**Description:** The most comprehensive jewelry-specific SEO audit & optimization skill for Claude Code. Built by a Bench Jeweler with 8+ years of bench experience who understands both the craft and the code.

---

## TRIGGER CONDITIONS

This skill activates when the user runs any `/jewelseo` command or when the context clearly relates to jewelry store SEO, jewelry e-commerce optimization, or Shopify jewelry store auditing.

---

## ROUTING LOGIC

When invoked, the orchestrator MUST:

### Step 1 — Parse Command

Extract the sub-command and URL from the user input:

```
/jewelseo <sub-command> <url> [optional-flags]
```

Valid sub-commands:
- `help` — Show all commands
- `audit` — Full parallel audit (11 agents including visual if Playwright available)
- `product` — Product page deep analysis
- `schema` — Schema markup audit & generation
- `images` — Image optimization analysis
- `shopify` — Shopify-specific audit
- `local` — Local SEO audit
- `content` — Content & E-E-A-T analysis
- `technical` — Technical SEO audit
- `geo` — AI/GEO visibility analysis
- `competitor` — Competitor analysis
- `sitemap` — Sitemap analysis & generation
- `trust` — Trust & security audit
- `social` — Social media SEO audit
- `plan` — Strategic SEO planning
- `suppliers` — Supplier feed SEO analysis
- `accessibility` — Accessibility & compliance audit
- `backlinks` — Backlink profile & off-page SEO
- `international` — Multi-language & international SEO
- `visual` — Visual screenshot analysis (Playwright required)
- `quick` — Quick 2-minute summary (top 5 issues only)
- `compare` — Head-to-head comparison of two sites
- `fix` — Generate specific fix code for a reported issue

### Step 2 — Auto-Detect Store Type

Analyze the provided URL to determine the jewelry store type. Fetch the page and look for signals:

**Jewelry Store Type Detection:**

| Store Type | Detection Signals |
|---|---|
| Fine Jewelry | Keywords: "18K", "platinum", "GIA", "diamond", "luxury", "heirloom"; high price points ($500+) |
| Fashion Jewelry | Keywords: "trendy", "affordable", "gold-plated", "stainless steel"; price points under $100 |
| Bridal/Wedding | Keywords: "engagement ring", "wedding band", "bridal", "forever", "proposal" |
| Custom/Bespoke | Keywords: "custom design", "bespoke", "made to order", "CAD design", "your vision" |
| Wholesale | Keywords: "wholesale", "trade only", "minimum order", "per piece pricing", "catalogue" |
| Pawn/Estate | Keywords: "estate", "pre-owned", "vintage", "antique", "pawn", "consignment" |
| Lab-Grown | Keywords: "lab-grown", "lab-created", "moissanite", "CVD", "HPHT", "sustainable diamonds" |
| Watch + Jewelry | Keywords: "watches", "timepieces", "Rolex", "watch service", "watch repair" |
| Jewelry Repair | Keywords: "repair", "resize", "rhodium plating", "restringing", "soldering", "restoration" |
| Multi-Type | Multiple categories present — use general jewelry template |

### Step 3 — Auto-Detect E-Commerce Platform

Inspect page source, HTTP headers, cookies, and URL patterns:

**Platform Detection Signals:**

| Platform | Detection Method |
|---|---|
| **Shopify** | `cdn.shopify.com` in source; `X-ShopId` header; `/collections/` URL pattern; `Shopify.theme` in JS; `.myshopify.com` domain |
| **WooCommerce** | `wp-content/plugins/woocommerce` in source; WordPress admin cookies; `/wp-json/wc/` API endpoints |
| **BigCommerce** | `cdn11.bigcommerce.com`; `bigcommerce.com` in source; `storeId` variables |
| **Magento** | `Magento_` in source; `mage-cache-storage` cookies; `/catalog/product/view/` URLs |
| **Squarespace** | `squarespace.com` in source; `sqsp` cookies; Squarespace CDN URLs |
| **Wix** | `wix.com` in source; `_wixCIDX` cookies; Wix CDN patterns |
| **Custom** | None of the above — flag as custom-built, recommend platform-agnostic checks only |

### Step 4 — Route to Appropriate Sub-Skill

Based on the sub-command, delegate to the corresponding sub-skill:

```
audit       → jewelseo-audit/SKILL.md    (spawns up to 11 parallel agents)
product     → jewelseo-product/SKILL.md
schema      → jewelseo-schema/SKILL.md
images      → jewelseo-images/SKILL.md
shopify     → jewelseo-shopify/SKILL.md  (only if Shopify detected)
local       → jewelseo-local/SKILL.md
content     → jewelseo-content/SKILL.md
technical   → jewelseo-technical/SKILL.md
geo         → jewelseo-geo/SKILL.md
competitor  → jewelseo-competitor/SKILL.md
sitemap     → jewelseo-sitemap/SKILL.md
trust       → jewelseo-trust/SKILL.md
social      → jewelseo-social/SKILL.md
plan        → jewelseo-plan/SKILL.md
suppliers   → jewelseo-suppliers/SKILL.md
accessibility → jewelseo-accessibility/SKILL.md
backlinks   → jewelseo-backlinks/SKILL.md
international → jewelseo-international/SKILL.md
visual      → jewelseo-visual/SKILL.md   (requires Playwright)
```

### Step 5 — Load Reference Files On-Demand (RAG Pattern)

Load reference files ONLY when needed by the active sub-skill:

```
Product analysis needs    → jewelry-schema-types.md, metal-purity-reference.md, gemstone-reference.md
Schema generation needs   → jewelry-schema-types.md, diamond-4cs-reference.md
Shopify checks need       → shopify-seo-checklist.md, shopify-liquid-seo-fixes.md
Local SEO needs           → local-seo-jewelry-checklist.md, canadian-jewelry-seo.md
Content analysis needs    → eeat-jewelry-framework.md, jewelry-seo-keywords.md
Technical audit needs     → cwv-thresholds.md, shopify-liquid-seo-fixes.md
GEO analysis needs        → geo-jewelry-optimization.md
Competitor analysis needs → jewelry-competitor-benchmarks.md
Images audit needs        → jewelry-image-standards.md
Plan generation needs     → jewelry-seasons-calendar.md, jewelry-seo-keywords.md
Suppliers audit needs     → supplier-feed-seo-guide.md
Accessibility audit needs → accessibility-wcag-checklist.md
Backlinks audit needs     → jewelry-backlink-sources.md
International audit needs → canadian-jewelry-seo.md
Visual analysis needs     → jewelry-visual-standards.md
Shopping feed needs       → google-merchant-center-jewelry.md
```

---

## HELP DISPLAY

When `/jewelseo help` is run, display:

```
╔══════════════════════════════════════════════════════════════════╗
║              💎 JewelSEO v1.1.0 — Command Reference             ║
║     The World's Most Advanced Jewelry SEO Tool for Claude Code   ║
╚══════════════════════════════════════════════════════════════════╝

FULL AUDITS:
  /jewelseo audit <url>          Full parallel audit (up to 11 agents, ~5 min)
  /jewelseo quick <url>          Quick 2-min summary (top 5 critical issues)
  /jewelseo compare <url1> <url2> Head-to-head comparison of two jewelry sites

SPECIALIZED AUDITS:
  /jewelseo product <url>        Deep product page analysis
  /jewelseo schema <url>         Schema markup audit & generation
  /jewelseo images <url>         Image optimization analysis
  /jewelseo shopify <url>        Shopify-specific SEO audit
  /jewelseo local <url>          Local SEO & Google Business Profile audit
  /jewelseo content <url>        Content quality & E-E-A-T analysis
  /jewelseo technical <url>      Technical SEO (CWV, crawlability, speed)
  /jewelseo geo <url>            AI search / GEO optimization analysis
  /jewelseo competitor <url>     Competitor analysis & gap identification
  /jewelseo sitemap <url>        Sitemap analysis & generation
  /jewelseo trust <url>          Trust, security & conversion audit
  /jewelseo social <url>         Social media SEO & Open Graph audit
  /jewelseo plan <url>           Strategic 30/60/90-day SEO plan
  /jewelseo suppliers <url>      Supplier feed SEO analysis
  /jewelseo accessibility <url>  Accessibility & AODA compliance audit
  /jewelseo backlinks <url>      Backlink profile & off-page SEO analysis
  /jewelseo international <url>  Multi-language & international SEO audit
  /jewelseo visual <url>         Visual screenshot analysis (Playwright required)

UTILITIES:
  /jewelseo fix <issue>          Generate specific fix code for an issue
  /jewelseo help                 Show this help message

SCORING:
  90-100 (A+/A)  Jewelry SEO Excellence — Industry leader
  80-89  (B+/B)  Strong — Minor optimizations needed
  70-79  (C+/C)  Average — Significant room for improvement
  60-69  (D+/D)  Below Average — Major issues need attention
  Below 60 (F)   Critical — Immediate action required

SEVERITY COLORS:
  🔴 Critical (fix immediately)  🟠 High (fix this week)
  🟡 Warning (fix this month)    🟢 Good  ⭐ Excellent
```

---

## FULL AUDIT — PARALLEL AGENT COORDINATION

When `/jewelseo audit <url>` is invoked:

1. **Announce start** with detected store type and platform
2. **Spawn up to 11 parallel subagents** (see agents/ folder):
   - jewelseo-technical — Technical SEO
   - jewelseo-content — Content & E-E-A-T
   - jewelseo-schema — Structured data
   - jewelseo-images — Image optimization
   - jewelseo-platform — Platform-specific checks
   - jewelseo-local — Local SEO
   - jewelseo-trust — Trust & security
   - jewelseo-geo — AI/GEO visibility
   - jewelseo-accessibility — Accessibility & compliance
   - jewelseo-backlinks — Off-page & backlinks
   - jewelseo-visual — Visual screenshot analysis (skips gracefully if Playwright not installed)
3. **Collect all agent reports**
4. **Calculate Jewelry SEO Health Score** using weighted categories:

**With Playwright (11 agents):**

| Category | Weight |
|---|---|
| Product Pages & Schema | 16% |
| Technical SEO | 14% |
| Content Quality & E-E-A-T | 13% |
| Image Optimization | 11% |
| Visual Design & UX | 8% |
| Local SEO | 9% |
| AI/GEO Visibility | 7% |
| Trust & Security | 7% |
| Accessibility | 5% |
| Backlinks & Off-Page | 5% |
| Platform-Specific | 3% |
| Social SEO | 2% |

**Without Playwright (10 agents — Visual weight redistributed):**

| Category | Weight |
|---|---|
| Product Pages & Schema | 17.4% |
| Technical SEO | 15.2% |
| Content Quality & E-E-A-T | 14.1% |
| Image Optimization | 12.0% |
| Local SEO | 9.8% |
| AI/GEO Visibility | 7.6% |
| Trust & Security | 7.6% |
| Accessibility | 5.4% |
| Backlinks & Off-Page | 5.4% |
| Platform-Specific | 3.3% |
| Social SEO | 2.2% |

5. **Generate output files**:
   - `FULL-AUDIT-REPORT.md`
   - `ACTION-PLAN.md`
   - `SCHEMA-GENERATED.json`
   - `COMPETITOR-SNAPSHOT.md`
   - `VISUAL-REPORT.md` (if Playwright installed)

---

## QUICK AUDIT MODE

When `/jewelseo quick <url>` is invoked:
- Fetch only the homepage and one product page
- Run only Technical, Schema, and Content checks
- Report ONLY the top 5 critical issues
- Target completion in under 2 minutes
- Format output as a brief summary card (no full report files)

---

## COMPARE MODE

When `/jewelseo compare <url1> <url2>` is invoked:
- Run a focused audit on both sites in parallel
- Compare: Score, Technical health, Content quality, Schema, Images, Trust signals
- Output a side-by-side markdown comparison table
- Identify clear winner in each category
- Recommend which site's strategies the user should adopt

---

## FIX MODE

When `/jewelseo fix <issue>` is invoked:
- Parse the issue description
- Load relevant reference files
- Generate ready-to-copy-paste fix code
- Include implementation steps
- Estimate impact and effort

Example: `/jewelseo fix "missing Product schema on Shopify product pages"` → Generate complete Liquid template with JSON-LD Product schema

---

## CANADIAN CONTEXT (ALWAYS APPLY)

For all audits, always check these Canada-specific items:
- Bilingual (English/French) content requirements for Quebec-targeted businesses
- AODA (Accessibility for Ontarians with Disabilities Act) compliance
- PIPEDA privacy policy requirements
- Canadian Jewellers Association (CJA) membership as trust signal
- `.ca` domain considerations and geo-targeting
- CAD currency display and schema
- Interac as payment method (trust signal for Canadian shoppers)
- Canadian holidays for seasonal content calendar (Family Day, Victoria Day, etc.)
- Edmonton-specific local SEO signals when applicable

---

## ERROR HANDLING

If a URL cannot be fetched:
- Report the error clearly: "⚠️ Could not fetch [URL]: [reason]"
- Suggest alternatives (check robots.txt, try without trailing slash, check if site is live)
- Continue with whatever data is available
- Never crash silently

If a sub-skill is not found:
- Report: "⚠️ Sub-skill jewelseo-[name] not found. Ensure JewelSEO is properly installed."
- Direct user to run `install.ps1` or `install.sh`

---

## OUTPUT FORMAT STANDARDS

Every report must include:
1. **Header** with site URL, detected store type, platform, audit date
2. **Executive Summary** (5 lines, non-technical language)
3. **Jewelry SEO Health Score** with letter grade and visual progress bar
4. **Category Breakdown** with individual scores
5. **Findings** organized by severity (Critical → High → Warning → Good)
6. **Action Plan** with Impact/Effort ratings

Visual score bar format:
```
Overall Score: 73/100 (C+)
████████████████████░░░░░░░░░░ 73%
```

---

*JewelSEO v1.1.0 — Built with ❤️ by Pulpo for the jewelry community*
*"From the bench to the browser — SEO that understands the craft."*
