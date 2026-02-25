# JewelSEO Commands Reference

> Complete reference for all 21 JewelSEO commands.

---

## Command Syntax

```
/jewelseo [command] [URL] [options]
```

All commands accept a URL as the primary argument. Some commands accept a second URL for comparison.

---

## Commands

### `/jewelseo audit`

**Full parallel audit with up to 11 agents.**

```
/jewelseo audit https://yourjewelrystore.com
```

Runs a comprehensive audit across all SEO dimensions. Spawns 10 specialized agents simultaneously (11 if Playwright is installed — adds visual screenshot analysis).

**Time:** 10–15 minutes
**Output:** 4–5 files — FULL-AUDIT-REPORT.md, ACTION-PLAN.md, SCHEMA-GENERATED.json, COMPETITOR-SNAPSHOT.md, VISUAL-REPORT.md (if Playwright installed)
**Score:** Overall Jewelry SEO Health Score (0–100)

**What it checks:**
- Technical SEO + Core Web Vitals
- Content + E-E-A-T framework
- Schema markup (Product, LocalBusiness, Organization)
- Image optimization (alt text, dimensions, format)
- Platform-specific issues (Shopify, WooCommerce, etc.)
- Local SEO + Google Business Profile
- Trust signals + security
- AI/GEO visibility (AI Overviews, ChatGPT, Perplexity)
- Accessibility (WCAG 2.1 AA + AODA)
- Backlink profile

---

### `/jewelseo product`

**Deep product page analysis.**

```
/jewelseo product https://yourstore.com/products/14k-gold-diamond-ring
```

Analyzes a single product page in depth. Best used after the full audit identifies product issues.

**Time:** 3–5 minutes
**Output:** Product page scorecard + optimized description + complete JSON-LD

**What it checks:**
- Title tag (jewelry keyword formula: Metal + Stone + Style + Type + Brand)
- H1 alignment with title
- Product description (length, uniqueness vs supplier feed, keyword use)
- Pricing display (CAD/USD/currency)
- Images (count, dimensions, alt text, naming)
- Variant organization (size, metal, stone)
- Trust signals on the page (certifications, reviews, guarantees)
- Related/complementary products
- URL structure
- All schema markup

---

### `/jewelseo schema`

**Schema markup audit + jewelry-specific JSON-LD generation.**

```
/jewelseo schema https://yourjewelrystore.com
```

Audits existing schema and generates complete, ready-to-use JSON-LD for all page types.

**Time:** 3–5 minutes
**Output:** Schema audit findings + generated JSON-LD templates

**Schema types generated:**
- `Product` with jewelry additionalProperty (karat, stone, certification)
- `JewelryStore` / `LocalBusiness`
- `Organization` with sameAs social profiles
- `BreadcrumbList`
- `FAQPage`
- `Service` (for repair, custom design)
- `AggregateRating`
- `VideoObject`
- `OfferShippingDetails` + `MerchantReturnPolicy`

---

### `/jewelseo images`

**Image optimization + alt text generation.**

```
/jewelseo images https://yourjewelrystore.com
```

Audits all images across the site and generates optimized alt text for products.

**Time:** 3–5 minutes
**Output:** Image audit report + alt text batch + Liquid srcset fix

**What it checks:**
- Missing alt text (generates replacements)
- Image dimensions (1000×1000px minimum for zoom)
- File format (WebP preferred, JPEG acceptable, PNG for transparency)
- File naming (keyword formula)
- Lazy loading implementation
- Image count per product page (6+ recommended)
- Google Visual Search optimization
- Pinterest vertical image ratio (2:3 = 1000×1500px)
- Image sitemap presence

**Alt text formula:**
```
[Color] [Karat/Metal] [Stone] [Cut] [Style] [Product Type] [Brand]
Example: "Round brilliant cut 1ct diamond solitaire engagement ring in 14K white gold"
```

---

### `/jewelseo shopify`

**Shopify-specific SEO audit and fixes.**

```
/jewelseo shopify https://yourshopifystore.com
```

Requires Shopify platform. Covers Shopify-specific issues that generic SEO tools miss.

**Time:** 5–8 minutes
**Output:** Shopify SEO audit + Liquid code fixes

**What it checks:**
- Dual URL duplicate content (`/products/` vs `/collections/*/products/`)
- Collection filter URLs (faceted navigation duplicate content)
- Canonical tag implementation in theme
- Image optimization (WebP, lazy loading in Dawn theme)
- Sitemap completeness (`/sitemap.xml`)
- Robots.txt configuration
- Collection page descriptions (SEO value often missed)
- Google Merchant Center / Shopping feed
- Shopify Markets setup (for multilingual/multicurrency)
- 404 errors and redirect setup
- App bloat (scripts slowing load time)

**Liquid code fixes provided:**
- Canonical tag fix
- Collection description snippet
- Hero image LCP preload
- Responsive WebP srcset
- BreadcrumbList JSON-LD
- Product schema injection
- noindex for cart/search/account pages

---

### `/jewelseo local`

**Local SEO + Google Business Profile optimization.**

```
/jewelseo local https://yourjewelrystore.com
```

For physical jewelry stores. Covers GBP, citations, NAP consistency, and local landing pages.

**Time:** 4–6 minutes
**Output:** Local SEO audit + GBP description template + local landing page template

**What it checks:**
- Google Business Profile completeness (18 checklist items)
- NAP consistency across 13+ directories
- Local schema (LocalBusiness, JewelryStore, geo coordinates)
- "Near me" keyword optimization
- Local landing page existence and quality
- Citations in Canadian/local directories
- Review quantity and response rate
- Local link building opportunities
- Edmonton/Alberta-specific signals (if applicable)

---

### `/jewelseo content`

**Content + E-E-A-T analysis with jewelry-specific framework.**

```
/jewelseo content https://yourjewelrystore.com
```

Evaluates content quality using Google's E-E-A-T framework adapted for jewelry retail.

**Time:** 5–8 minutes
**Output:** E-E-A-T scorecard + content gap analysis + 12-month content calendar

**E-E-A-T dimensions (jewelry-specific):**
- **Experience:** Workshop photos, bench process content, "how we make it" pages
- **Expertise:** GIA/IGI certifications displayed, staff bio pages, technical guides
- **Authoritativeness:** CJA membership, press mentions, awards, industry associations
- **Trustworthiness:** SSL, clear policies, certifications, transparent pricing

**Content inventory check (9 required pages):**
1. Diamond/stone education guide
2. Metal types guide (gold, platinum, silver)
3. Ring sizing guide
4. Care and cleaning instructions
5. Custom jewelry process page
6. Certification and authenticity page
7. About us with jeweler credentials
8. FAQ page (AI Overview eligibility)
9. Seasonal/gift guides

---

### `/jewelseo technical`

**Technical SEO + Core Web Vitals analysis.**

```
/jewelseo technical https://yourjewelrystore.com
```

Covers all technical SEO dimensions with jewelry-specific context.

**Time:** 4–6 minutes
**Output:** Technical audit + priority fix list with implementation time estimates

**Core Web Vitals targets:**
- LCP < 2.5s (jewelry hero images are the #1 culprit)
- INP < 200ms (replaced FID March 2024)
- CLS < 0.1 (font/image loading shifts)
- TTFB < 800ms

**What it checks:**
- HTTPS + security headers (HSTS, CSP, X-Frame-Options)
- Crawlability (robots.txt, noindex tags)
- Indexability (canonical tags, meta robots)
- URL structure (keyword-rich, no parameters indexed)
- Internal linking (product → collection → homepage)
- Mobile rendering (tap targets, font size, zoom)
- JavaScript rendering issues
- Page speed by page type

---

### `/jewelseo geo`

**AI Overviews / GEO optimization for ChatGPT, Perplexity, Gemini.**

```
/jewelseo geo https://yourjewelrystore.com
```

Optimizes for visibility in AI-generated search results and citation in AI assistants.

**Time:** 4–6 minutes
**Output:** GEO audit + llms.txt template + AI-optimized FAQ content

**What it checks:**
- AI Overview presence for target keywords
- AI crawler access (GPTBot, ClaudeBot, PerplexityBot, Google-Extended)
- Content structure for AI citation (Answer First format)
- Entity clarity (is the store clearly identifiable?)
- Comparison content (lab-grown vs natural, 14K vs 18K)
- FAQ page with direct-answer format
- llms.txt file existence
- Structured data richness

---

### `/jewelseo competitor`

**Competitor analysis + keyword and content gap matrix.**

```
/jewelseo competitor https://yourjewelrystore.com
```

Identifies local and national competitors, then builds a gap analysis matrix.

**Time:** 8–12 minutes
**Output:** Competitor comparison matrix + keyword gap matrix + content gap analysis

**Analysis dimensions:**
- Domain authority / backlink profile
- Keyword rankings overlap
- Content volume and quality
- Schema markup implementation
- Local SEO strength
- Social proof (reviews, followers)
- Product range coverage

---

### `/jewelseo sitemap`

**Sitemap analysis + image sitemap generation.**

```
/jewelseo sitemap https://yourjewelrystore.com
```

Audits existing sitemaps and generates optimized replacements.

**Time:** 3–5 minutes
**Output:** Sitemap audit + XML sitemap templates + Shopify Liquid image sitemap

**What it generates:**
- Sitemap index XML
- Product sitemap with `<image:image>` extensions
- Collection/category sitemap
- Blog/content sitemap
- Shopify Liquid image sitemap generator snippet

---

### `/jewelseo trust`

**Trust signals, SSL, certifications, and policies audit.**

```
/jewelseo trust https://yourjewelrystore.com
```

Evaluates all trust signals that affect conversion rate and E-E-A-T scores.

**Time:** 3–5 minutes
**Output:** Trust scorecard + improvement priority plan

**Trust categories:**
- Security (SSL, security badges, payment icons)
- Certifications (GIA, AGS, IGI displayed prominently)
- Policies (return, shipping, warranty, privacy)
- Contact (phone, address, live chat, hours)
- Social proof (reviews, testimonials, press)
- Ethical sourcing (conflict-free, lab-grown disclosure)
- Financial trust (financing options, price match)

---

### `/jewelseo social`

**OG tags, Pinterest Rich Pins, and Video SEO.**

```
/jewelseo social https://yourjewelrystore.com
```

Covers all social media SEO signals including Open Graph, Twitter Cards, Pinterest, Instagram, and YouTube.

**Time:** 3–5 minutes
**Output:** Social SEO audit + OG tag templates for all page types + Pinterest strategy

**What it checks:**
- Open Graph tags (og:title, og:description, og:image, og:type)
- Twitter Card tags
- Pinterest Rich Pins eligibility and implementation
- Pinterest image dimensions (1000×1500px vertical)
- Instagram Shopping catalog connection
- YouTube VideoObject schema
- TikTok Shop integration (if applicable)
- Facebook Product Catalog

---

### `/jewelseo plan`

**30/60/90-day SEO strategy + content calendar.**

```
/jewelseo plan https://yourjewelrystore.com
```

Generates a complete strategic plan based on audit findings and store type.

**Time:** 5–8 minutes
**Output:** 30/60/90-day sprint plan + 12-month keyword strategy + content calendar + KPI targets

**Plan structure:**
- **Month 1 (Days 1–30):** Technical fixes, schema markup, quick wins
- **Month 2 (Days 31–60):** Content creation, local SEO, product page optimization
- **Month 3 (Days 61–90):** Link building, GEO optimization, competitive positioning

---

### `/jewelseo suppliers`

**Supplier feed duplicate content detection and strategy.**

```
/jewelseo suppliers https://yourjewelrystore.com
```

Identifies and fixes duplicate content from supplier feeds (Stuller, RapNet, Polygon, etc.).

**Time:** 4–6 minutes
**Output:** Duplicate content audit + differentiation strategy + AI-assisted rewrite workflow

**Differentiation levels:**
1. **Expand** — Add metal details, setting style, care instructions (light lift)
2. **Rewrite** — Completely rewrite from your brand voice (moderate lift)
3. **Create** — Original story-driven content with brand personality (high value)

---

### `/jewelseo accessibility`

**WCAG 2.1 AA + AODA compliance audit.**

```
/jewelseo accessibility https://yourjewelrystore.ca
```

Checks accessibility compliance, particularly important for Canadian stores (AODA).

**Time:** 4–6 minutes
**Output:** WCAG/AODA checklist results + code fixes + compliance priority list

**Jewelry-specific accessibility issues:**
- Color swatch alternatives (not just color names)
- Jewelry gallery keyboard navigation
- Ring size selector accessibility
- Product zoom accessibility
- Video captions for process videos

---

### `/jewelseo backlinks`

**Backlink profile + link building opportunities.**

```
/jewelseo backlinks https://yourjewelrystore.com
```

Assesses the off-page SEO profile and identifies link building opportunities.

**Time:** 4–6 minutes
**Output:** Backlink assessment + opportunity list + outreach templates

**Outreach templates included:**
- Press pitch (JCK, National Jeweler, Rapaport)
- Wedding blog collaboration
- Unlinked mention reclaim
- Broken link replacement

---

### `/jewelseo international`

**hreflang + bilingual SEO (English/French for Canada).**

```
/jewelseo international https://yourjewelrystore.ca
```

Covers multi-language implementation, particularly EN/FR for Canadian stores.

**Time:** 3–5 minutes
**Output:** hreflang audit + HTML tag implementations + bilingual strategy

**hreflang validations:**
- Correct locale codes (en-CA, fr-CA, not en/fr)
- Reciprocal hreflang links
- x-default tag
- Sitemap hreflang implementation
- No noindex on hreflang targets

---

### `/jewelseo visual`

**Real browser screenshot analysis across 5 viewports.**

```
/jewelseo visual https://yourjewelrystore.com
```

Captures live screenshots using Playwright and analyzes visual design quality. **Requires Playwright** (`pip install playwright && playwright install chromium`).

**Time:** 5–8 minutes
**Output:** VISUAL-REPORT.md — screenshot analysis + visual score (0–100)

**Viewports captured:**
- Desktop 1920×1080
- Laptop 1366×768
- Tablet 768×1024
- Mobile 375×812
- Mobile-small 320×568

**What it checks:**
- Above-the-fold visual impact and hero image quality
- Navigation clarity and menu accessibility
- Product image quality (background, lighting, composition)
- CTA button visibility, contrast ratios (WCAG AA), and placement
- Mobile experience (touch targets, font size, overflow)
- Typography readability and brand consistency
- Layout shift detection (CLS) via load timeline screenshots (1s/3s/5s)
- Popup/cookie banner interference with content

**If Playwright is not installed:**
Returns a graceful skip message with installation instructions. All other `/jewelseo` commands work without Playwright.

---

### `/jewelseo quick`

**2-minute summary of top 5 critical issues.**

```
/jewelseo quick https://yourjewelrystore.com
```

Fast surface-level scan for the most impactful issues. Use this for a rapid first look.

**Time:** 1–2 minutes
**Output:** Top 5 issues with severity and `/jewelseo` fix commands

---

### `/jewelseo compare`

**Head-to-head comparison of two jewelry sites.**

```
/jewelseo compare https://mystore.com https://competitor.com
```

Compares two sites across all SEO dimensions. Shows where you lead and where you lag.

**Time:** 8–12 minutes
**Output:** Side-by-side comparison matrix with gap analysis

---

### `/jewelseo help`

**Display all available commands.**

```
/jewelseo help
```

Prints the full command reference with examples.

---

## Global Options

### Specifying Store Type

If auto-detection is wrong, specify manually:

```
/jewelseo audit https://yourstore.com --type=bridal
/jewelseo audit https://yourstore.com --type=lab-grown
/jewelseo audit https://yourstore.com --type=repair
```

Valid types: `fine`, `fashion`, `bridal`, `custom`, `wholesale`, `estate`, `lab-grown`, `watch`, `repair`, `online-only`, `multi-location`, `canadian`

### Specifying Platform

```
/jewelseo audit https://yourstore.com --platform=shopify
/jewelseo audit https://yourstore.com --platform=woocommerce
```

Valid platforms: `shopify`, `woocommerce`, `bigcommerce`, `magento`, `squarespace`, `wix`, `custom`

---

## Severity Color Legend

- 🔴 **Critical** — Fix immediately (blocking rankings or causing penalties)
- 🟠 **High** — Fix this week (significant traffic impact)
- 🟡 **Warning** — Fix this month (moderate improvement opportunity)
- 🟢 **Good** — Working well (maintain)
- ⭐ **Excellent** — Best-in-class implementation (reference for other areas)

---

*See also: [Scoring System](scoring-system.md) | [Getting Started](getting-started.md)*
