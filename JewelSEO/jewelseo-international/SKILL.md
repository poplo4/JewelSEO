# JewelSEO — Multi-Language & International SEO

**Sub-Skill:** jewelseo-international
**Trigger:** `/jewelseo international <url>`
**Reference Files:** canadian-jewelry-seo.md
**Output:** International SEO audit + hreflang generation + bilingual strategy

---

## OVERVIEW

For Canadian jewelry stores, bilingual SEO (English/French) is critical for reaching Quebec and francophone markets. For stores selling internationally, proper hreflang implementation prevents duplicate content issues and ensures the right language/region version ranks in the right country.

---

## CHECKS

### Section 1 — Hreflang Implementation

**Check H1 — Hreflang Present (If Multiple Languages)**
- PASS: `<link rel="alternate" hreflang="x">` tags present on all pages with language variations
- FAIL: Multiple language versions exist but no hreflang (Google ranks wrong version in wrong country)
- N/A: Single language, single country store (skip this section)

**Check H2 — Self-Referencing hreflang**
- PASS: Every page includes hreflang pointing to itself
  ```html
  <!-- On the English page: -->
  <link rel="alternate" hreflang="en-ca" href="https://example.com/en/rings">
  <link rel="alternate" hreflang="fr-ca" href="https://example.com/fr/bagues">
  <link rel="alternate" hreflang="x-default" href="https://example.com/rings">
  ```
- FAIL: Self-referencing hreflang missing (common error)

**Check H3 — Reciprocal Hreflang**
- PASS: If page A points to page B in hreflang, page B must point back to page A
- FAIL: One-directional hreflang (Google ignores non-reciprocal hreflang)

**Check H4 — Correct Language Codes**
Valid hreflang codes for Canadian jewelry stores:
- `en-ca` — English, Canada
- `fr-ca` — French, Canada
- `en-us` — English, United States (if targeting US market)
- `x-default` — Default/fallback version

Common errors to check for:
- `en` instead of `en-ca` (language only, no region)
- `english` or `french` (not valid ISO codes)
- `ca` (wrong — this is the country code, not language)
- `fr` without region (acceptable but less specific)

**Check H5 — x-default Hreflang**
- PASS: `x-default` hreflang present pointing to main/default version
- FAIL: No x-default (Google may not know which version to show to non-targeted users)

**Check H6 — Consistent Implementation Method**
Hreflang can be in: `<head>` HTML tags, HTTP headers, or XML sitemap.
- PASS: Consistent use of one method throughout site
- FAIL: Mixed implementation (HTML + sitemap) causing conflicts

**Check H7 — Valid URLs in Hreflang**
- PASS: All hreflang URLs return 200 status
- FAIL: Any hreflang URL returning 404, redirect, or error

**Check H8 — Absolute URLs**
- PASS: All hreflang URLs are absolute (`https://example.com/fr/bagues`)
- FAIL: Relative URLs in hreflang (Google cannot process these)

---

### Section 2 — French Content Quality (Canada Specific)

**Check FR1 — Translation Quality**
- PASS: Content professionally translated or written by native French speaker
- FAIL: Machine translation with obvious errors (Google Translate / DeepL without editing)
- Test: Paste French product descriptions into a native-speaker review tool or read manually for obvious errors

**Check FR2 — French SEO Keyword Research**
- PASS: French pages target French-language jewelry keywords, not direct word-for-word translation of English keywords
  - "bague de fiançailles" not just "engagement ring" in French
  - "bijouterie" not just "jewelry" in French
- FAIL: French pages use English keyword strategy directly translated

**Key French Jewelry Keywords:**
- bijouterie / bijoutier — jewelry store / jeweler
- bague de fiançailles — engagement ring
- alliance / anneau de mariage — wedding band / ring
- diamant — diamond
- or jaune / or blanc / or rose — yellow/white/rose gold
- platine — platinum
- argent sterling — sterling silver
- bijoux personnalisés — custom jewelry
- réparation de bijoux — jewelry repair
- certificat GIA — GIA certificate

**Check FR3 — French Meta Tags**
- PASS: Title tags and meta descriptions in French on French pages (not English)
- FAIL: French pages with English meta tags

**Check FR4 — French URLs**
- PASS: French URLs use French words: `/fr/bagues-fiancailles` or `/bagues-de-fiancailles`
- WARNING: English URL slugs for French content: `/fr/engagement-rings` (acceptable but not ideal)

**Check FR5 — French GBP Description**
- PASS: Google Business Profile has French description option (GBP allows multiple languages)
- WARNING: GBP description in English only for stores targeting French market

---

### Section 3 — International E-Commerce

**Check IE1 — Currency Display**
- PASS: CAD displayed for Canadian visitors, USD for US visitors (if targeting US)
- FAIL: All prices USD only on .ca domain
- FAIL: No currency indicator (customers unsure which currency)

**Check IE2 — International Shipping Schema**
- PASS: OfferShippingDetails schema specifies shipping destinations and rates
- FAIL: Shipping schema only covers domestic (if selling internationally)

**Check IE3 — Canadian Domain (.ca)**
- PASS: `.ca` domain used for Canadian-primary business
- WARNING: `.com` domain only (less local trust signal for Canadian customers)

**Check IE4 — Geotargeting in Google Search Console**
- PASS: GSC Geotargeting set to Canada for .com domains targeting Canada
- WARNING: Not verifiable externally — remind user to check GSC International Targeting

**Check IE5 — Shopify Markets (if Shopify)**
- PASS: Shopify Markets configured for international selling (different currencies, countries)
- WARNING: Selling internationally but no Shopify Markets setup

**Check IE6 — International Payment Methods**
For Canadian stores, confirm these are listed/accepted:
- Interac (Canadian debit — major trust signal for Canadian customers)
- Credit cards (Visa, MC, Amex)
- For international: PayPal, regional payment methods

**Check IE7 — Bilingual Customer Service**
- PASS: Contact page indicates service in both English and French
- WARNING: French content on site but no indication of French customer service capability

---

### Section 4 — Canadian-Specific SEO

**Check CA1 — Canadian Jewellers Association (CJA)**
- PASS: CJA membership displayed with badge linking to CJA directory listing
- WARNING: CJA member but not displaying membership badge

**Check CA2 — Canada-Specific Content**
- PASS: Content references Canadian context:
  - Prices in CAD
  - Canadian shipping (Canada Post, Purolator)
  - Canadian jewelry hallmarks (585 for 14K, 750 for 18K)
  - Canadian certifications (CJA, Jewellers Vigilance Canada)
- FAIL: Generic US-centric content on Canadian site

**Check CA3 — French Language Compliance**
For federal businesses (interprovincial trade) and Quebec businesses:
- PASS: French version available if significant French-speaking market
- NOTE: Not a legal SEO issue per se, but business requirement for Quebec

**Check CA4 — PIPEDA Privacy Compliance**
- PASS: Privacy policy mentions PIPEDA (Personal Information Protection and Electronic Documents Act)
- FAIL: No mention of Canadian privacy law compliance

**Check CA5 — Canadian Tax Display**
- PASS: Prices display as "from $X + taxes" or clear tax note for Canadian shoppers
- FAIL: No tax information (Canadian customers confused about final price)

---

## GENERATED OUTPUT

### Hreflang Tags Generator

For a Canadian jewelry store with English/French:

**HTML head tags (on every page):**
```html
<!-- On English pages: -->
<link rel="alternate" hreflang="en-ca" href="https://example.com/en/[page-slug]">
<link rel="alternate" hreflang="fr-ca" href="https://example.com/fr/[french-slug]">
<link rel="alternate" hreflang="x-default" href="https://example.com/[page-slug]">

<!-- On French pages: -->
<link rel="alternate" hreflang="en-ca" href="https://example.com/en/[page-slug]">
<link rel="alternate" hreflang="fr-ca" href="https://example.com/fr/[french-slug]">
<link rel="alternate" hreflang="x-default" href="https://example.com/[page-slug]">
```

**Sitemap hreflang format:**
```xml
<url>
  <loc>https://example.com/engagement-rings</loc>
  <xhtml:link rel="alternate" hreflang="en-ca" href="https://example.com/engagement-rings"/>
  <xhtml:link rel="alternate" hreflang="fr-ca" href="https://example.com/bagues-fiancailles"/>
  <xhtml:link rel="alternate" hreflang="x-default" href="https://example.com/engagement-rings"/>
</url>
<url>
  <loc>https://example.com/bagues-fiancailles</loc>
  <xhtml:link rel="alternate" hreflang="en-ca" href="https://example.com/engagement-rings"/>
  <xhtml:link rel="alternate" hreflang="fr-ca" href="https://example.com/bagues-fiancailles"/>
  <xhtml:link rel="alternate" hreflang="x-default" href="https://example.com/engagement-rings"/>
</url>
```

### Bilingual SEO Strategy Recommendation

```markdown
## Bilingual SEO Strategy for Canadian Jewelry Stores

### Option A — Full Bilingual (Recommended for Quebec-targeting)
- Create /en/ and /fr/ subfolders
- Full French translation of all product pages, categories, and key content
- French keyword research and separate French SEO strategy
- Estimated effort: 40-80 hours initial + ongoing maintenance

### Option B — Key Pages in French (Minimum viable)
- Translate homepage, engagement ring pages, contact page
- Add French hreflang on translated pages only
- Estimated effort: 8-16 hours initial

### Option C — English Only with French GBP
- Keep website English-only
- Add French GBP description
- Note: Significant missed opportunity for Quebec French searches
```

---

## SCORING

| Category | Weight |
|---|---|
| Hreflang implementation | 35% |
| French content quality | 25% |
| Canadian-specific elements | 25% |
| International e-commerce setup | 15% |

---

*JewelSEO v1.1.0 — jewelseo-international sub-skill*
