# JewelSEO — Technical SEO Audit

**Sub-Skill:** jewelseo-technical
**Trigger:** `/jewelseo technical <url>`
**Reference Files:** cwv-thresholds.md, shopify-liquid-seo-fixes.md
**Output:** Technical SEO audit report + prioritized fix list with estimated implementation time

---

## OVERVIEW

Technical SEO ensures Google can crawl, render, and index a jewelry site properly. For jewelry e-commerce, Core Web Vitals are especially critical — high-resolution jewelry images and product zoom features commonly cause performance issues. HTTPS is non-negotiable for trust in luxury purchases.

---

## TECHNICAL CHECKS

### Section 1 — Core Web Vitals (CWV)

**CWV Source:** Use PageSpeed Insights / CrUX data when available. Fall back to lab data.

**Check CWV1 — LCP (Largest Contentful Paint)**
- PASS (Good): Under 2.5 seconds
- WARNING (Needs Improvement): 2.5–4.0 seconds
- FAIL (Poor): Over 4.0 seconds

Common jewelry LCP culprits:
- Hero banner image not preloaded (`<link rel="preload" as="image">`)
- First product image lazy-loaded (should be eager)
- Render-blocking CSS/fonts delaying image load
- Unoptimized hero image (should be WebP, under 100KB)

**Fix:**
```html
<!-- Preload LCP image -->
<link rel="preload" as="image" href="/images/hero-banner.webp" fetchpriority="high">

<!-- Ensure first product image is eager, not lazy -->
<img src="ring.webp" loading="eager" fetchpriority="high" alt="...">
```

**Check CWV2 — INP (Interaction to Next Paint)** [Replaced FID in March 2024]
- PASS (Good): Under 200ms
- WARNING (Needs Improvement): 200–500ms
- FAIL (Poor): Over 500ms

Common jewelry INP culprits:
- Jewelry product zoom scripts blocking main thread
- Too many Shopify/WooCommerce apps
- Third-party chat widgets, loyalty apps
- Large JavaScript bundles

**Check CWV3 — CLS (Cumulative Layout Shift)**
- PASS (Good): Under 0.1
- WARNING (Needs Improvement): 0.1–0.25
- FAIL (Poor): Over 0.25

Common jewelry CLS culprits:
- Product images without width/height attributes (shifts as images load)
- Promotional banner/announcement bar loading late
- Custom font loading causing text reflow
- Dynamic price/stock injection from apps

**Fix:**
```html
<!-- Always set width and height on product images -->
<img src="ring.jpg" width="800" height="800" alt="...">
```

### Section 2 — HTTPS & Security

**Check SEC1 — HTTPS Everywhere**
- PASS: All pages serve HTTPS, no mixed content warnings
- FAIL: Any page serves HTTP or contains HTTP resources (images, scripts, iframes)
- CRITICAL for jewelry: luxury purchase trust destroyed by security warnings

**Check SEC2 — SSL Certificate Validity**
- PASS: Valid SSL certificate, not expired, matches domain
- FAIL: Expired or mismatched SSL certificate

**Check SEC3 — HTTP to HTTPS Redirect**
- PASS: http://domain.com redirects 301 to https://domain.com
- FAIL: Both HTTP and HTTPS serve content (duplicate content)

**Check SEC4 — Security Headers**
- PASS: All headers present:
  - `Strict-Transport-Security` (HSTS) — forces HTTPS
  - `X-Content-Type-Options: nosniff`
  - `X-Frame-Options: SAMEORIGIN` (prevents clickjacking)
  - `Content-Security-Policy` — controls resource loading
  - `Referrer-Policy`
- WARNING: Some headers missing
- FAIL: No security headers (especially important for e-commerce trust)

**Check SEC5 — www vs non-www**
- PASS: One version (www or non-www) is canonical, other redirects
- FAIL: Both serve content (duplicate domain issue)

### Section 3 — Crawlability

**Check CR1 — robots.txt Accessible**
- PASS: /robots.txt returns 200 with valid content
- FAIL: 404 or 500 error on robots.txt

**Check CR2 — No Critical Pages Blocked**
- PASS: Product and collection pages crawlable
- FAIL: `Disallow: /products/` or `Disallow: /collections/` in robots.txt

**Check CR3 — XML Sitemap**
- PASS: /sitemap.xml returns 200 with valid XML
- FAIL: No sitemap found

**Check CR4 — Sitemap in robots.txt**
- PASS: `Sitemap: https://domain.com/sitemap.xml` in robots.txt
- FAIL: Sitemap not referenced in robots.txt

**Check CR5 — Google Search Console Verification**
- PASS: GSC verification tag or file present
- WARNING: Cannot verify externally — remind user to check GSC

**Check CR6 — Crawl Errors (404s)**
- PASS: No 404 errors on internal links
- FAIL: Internal 404s detected (broken product links, moved collections)
- Fix: Implement 301 redirects for all moved/deleted pages

**Check CR7 — Server Response Time (TTFB)**
- PASS: Under 800ms Time to First Byte
- WARNING: 800ms–2s
- FAIL: Over 2s (hosting issue or server-side rendering problem)

### Section 4 — Indexability

**Check IX1 — Meta Robots Tags**
- PASS: Important pages have `<meta name="robots" content="index, follow">` or no meta robots tag (default is index)
- FAIL: `noindex` on product pages, collection pages, or other important pages

**Check IX2 — X-Robots-Tag HTTP Header**
- PASS: No `noindex` in HTTP headers on important pages
- FAIL: Server-level noindex blocking key pages

**Check IX3 — Canonical Tags**
- PASS: Self-referencing canonical on all pages, correct canonical on duplicate-risk pages
- FAIL: Missing canonicals, wrong canonicals, or circular canonicals

**Check IX4 — Noindex Pages in Sitemap**
- FAIL: Any `noindex` page included in sitemap (contradictory signal to Google)
- PASS: Sitemap contains only indexable pages

**Check IX5 — Indexed Page Count (Estimate)**
- Compare: Google search `site:domain.com` count vs actual page count
- WARNING: Large discrepancy may indicate crawl issues or manual action

### Section 5 — URL Structure

**Check URL1 — URL Format**
- PASS: URLs are lowercase, hyphen-separated, descriptive
  - GOOD: `/collections/diamond-engagement-rings`
  - GOOD: `/products/14k-white-gold-solitaire-ring`
- FAIL: URLs contain uppercase, underscores, spaces, or special characters
- FAIL: URLs contain query parameters that are indexed (session IDs, tracking params)

**Check URL2 — URL Length**
- PASS: Under 75 characters
- WARNING: 75-100 characters
- FAIL: Over 100 characters

**Check URL3 — URL Depth**
- PASS: Products reachable within 3 clicks from homepage
- WARNING: Products buried 4-5 clicks deep
- FAIL: Products 6+ clicks from homepage (crawl depth issue)

**Check URL4 — Trailing Slash Consistency**
- PASS: Consistent use of trailing slash (or no trailing slash) across all URLs
- FAIL: Some URLs with, some without (duplicate content)

### Section 6 — Internal Linking

**Check IL1 — Orphan Pages**
- FAIL: Pages with no internal links pointing to them (Google may not find them)
- PASS: All pages linked from at least one other page

**Check IL2 — Internal Link Anchor Text**
- PASS: Anchor text is descriptive ("diamond engagement rings" not "click here")
- FAIL: Generic anchor text throughout

**Check IL3 — Link Depth**
- PASS: Homepage links to main category pages, categories link to products
- FAIL: Flat link structure (homepage tries to link directly to all products)

**Check IL4 — Broken Internal Links**
- FAIL: Any internal link returning 4xx or 5xx status code
- PASS: All internal links return 200

### Section 7 — Mobile & Rendering

**Check MOB1 — Mobile-First Indexing Ready**
- PASS: Mobile version has same content as desktop (images, text, schema, links)
- FAIL: Mobile version hides content from desktop (hidden tabs, accordions not crawlable)

**Check MOB2 — Viewport Meta Tag**
- PASS: `<meta name="viewport" content="width=device-width, initial-scale=1">` in all pages
- FAIL: Missing viewport meta tag

**Check MOB3 — Touch Target Size**
- PASS: Buttons and links minimum 44×44px on mobile
- FAIL: Small tappable areas (especially product filter buttons)

**Check MOB4 — JavaScript Rendering**
- PASS: Critical content (product names, descriptions, prices) present in initial HTML (SSR) or fast hydration
- FAIL: Critical content only rendered by JavaScript (Google may not index it)

**Check MOB5 — Font Size**
- PASS: Body text minimum 16px on mobile
- FAIL: Text under 12px requires zooming on mobile

### Section 8 — International & Multilingual

**Check INT1 — hreflang (If Applicable)**
- PASS: Correct hreflang tags for all language/region variations
- FAIL: hreflang errors (wrong language codes, missing self-referencing hreflang, x-default missing)

**Check INT2 — Geotargeting**
- PASS: Google Search Console geotargeting set to target country (if applicable)
- WARNING: Not verifiable externally

---

## PRIORITY FIX LIST OUTPUT FORMAT

```markdown
## Technical SEO Fix Priority List

### 🔴 Critical — Fix Today

| Priority | Issue | Pages Affected | Est. Time | Impact |
|---|---|---|---|---|
| 1 | [Issue] | [Page count] | [Time] | [High/Med/Low] |

**Fix Details:**
[Issue description]
**Root cause:** [What's causing it]
**Fix:**
```code
[Ready-to-implement fix]
```
**Verification:** [How to confirm it's fixed]

### 🟠 High — Fix This Week
[Same format]

### 🟡 Medium — Fix This Month
[Same format]

### 🔵 Low — Backlog
[Same format]
```

---

## SCORING

| Category | Weight |
|---|---|
| Core Web Vitals | 30% |
| HTTPS & Security | 20% |
| Crawlability | 20% |
| Indexability | 15% |
| URL Structure | 10% |
| Internal Linking | 5% |

---

*JewelSEO v1.1.0 — jewelseo-technical sub-skill*
