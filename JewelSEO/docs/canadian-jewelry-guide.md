# Canadian Jewelry SEO Guide

> Built for Canadian jewelers. From Edmonton with love.

---

## Why Canada Is Different

Canadian jewelry stores operate in a unique regulatory, cultural, and competitive environment:

- **AODA** (Accessibility for Ontarians with Disabilities Act) — Web accessibility is the law in Ontario
- **PIPEDA** — Federal privacy law with specific website requirements
- **Bilingual market** — English and French; Quebec requires French first
- **Canadian Jewellers Association (CJA)** — Canada's primary industry trust signal
- **Interac payments** — A Canadian trust signal that affects conversion
- **`.ca` domains** — Stronger local SEO signal than `.com` for Canadian searches
- **Canadian holidays** — Thanksgiving in October, not November; Victoria Day; Canada Day
- **No State — Provinces** — Ontario, Alberta, BC, Quebec; local SEO terminology differs

---

## AODA Compliance

### What Is AODA?

The Accessibility for Ontarians with Disabilities Act (AODA) requires Ontario businesses to meet WCAG 2.0 Level AA standards for web content. This became mandatory for:
- Large organizations (50+ employees): January 1, 2021
- Small organizations (1–49 employees): January 1, 2021 (private sector)

**Fines for non-compliance:** Up to $100,000/day for corporations; $50,000/day for individuals.

### Key AODA Requirements for Jewelry Stores

| Requirement | WCAG Criterion | Common Jewelry Issue |
|---|---|---|
| All images have descriptive alt text | 1.1.1 | Product images with file names as alt |
| Color is not the only way to convey info | 1.4.1 | Metal color swatches with no text label |
| Text contrast ratio ≥ 4.5:1 | 1.4.3 | Light gold text on white background |
| Keyboard navigation works | 2.1.1 | Image gallery not keyboard accessible |
| Focus indicators visible | 2.4.7 | Hidden focus rings for "clean" look |
| Forms have labels | 1.3.1 | "Ring Size" selector without label |
| Videos have captions | 1.2.2 | Workshop process videos |

### Running Your AODA Audit

```
/jewelseo accessibility https://yourstore.ca
```

This runs a WCAG 2.1 AA audit (which exceeds AODA's WCAG 2.0 AA requirement) and flags AODA-specific issues with Ontario fine amounts.

---

## PIPEDA Compliance

### What Is PIPEDA?

The Personal Information Protection and Electronic Documents Act governs how Canadian businesses collect, use, and disclose personal information.

### Required Privacy Policy Elements for Jewelry Store Websites

Your privacy policy must address:

1. **What you collect:** Name, email, shipping address, payment info (last 4 digits), purchase history
2. **How you use it:** Order fulfillment, marketing emails (with consent), analytics
3. **Third parties:** Payment processor (Shopify Payments, Stripe), shipping carriers, email service
4. **Data retention:** How long you keep order records
5. **User rights:** How customers can request access or deletion of their data
6. **Contact:** Privacy officer contact information

**Template opening language:**
```
[Store Name] is committed to protecting your personal information in
accordance with Canada's Personal Information Protection and Electronic
Documents Act (PIPEDA) and applicable provincial privacy laws.
```

### Email Marketing Consent (CASL)

Canada's Anti-Spam Legislation (CASL) requires **explicit consent** before sending commercial emails:
- Checkbox on checkout (unchecked by default): "I'd like to receive emails about new jewelry and exclusive offers"
- Keep records of consent with timestamp and IP
- Easy unsubscribe in every email

---

## Canadian Jewellers Association (CJA)

The CJA is the most important trust signal for Canadian jewelry stores.

### Why CJA Membership Matters for SEO

- Backlink from canadianjewellers.com (DA 42)
- Member directory listing (local citation)
- "CJA Member" badge on your website = E-E-A-T signal
- Access to the Canadian Jewellery Retailer Excellence (CJRE) certification

### How to Use CJA Membership for SEO

1. **Display the badge** prominently on your homepage and product pages
2. **Add to schema:** Include CJA in your `Organization` schema's `memberOf` property
3. **Link to your CJA profile** from your About Us page
4. **Add to NAP directories** as a trust qualifier

**Schema example:**
```json
{
  "@type": "JewelryStore",
  "memberOf": {
    "@type": "Organization",
    "name": "Canadian Jewellers Association",
    "url": "https://canadianjewellers.com"
  }
}
```

---

## Bilingual SEO (EN/FR)

### Who Needs Bilingual SEO?

- **Must:** Quebec-based stores (OQLF requires French primary)
- **Should:** National stores with significant Quebec traffic
- **Consider:** Ontario stores near Quebec, or stores with French-Canadian customer base

### Technical Implementation

**Option A: Subdirectory (Recommended)**
```
yourstore.ca/en/   ← English
yourstore.ca/fr/   ← French
```

**Option B: Subdomain**
```
en.yourstore.ca
fr.yourstore.ca
```

**Option C: Domain**
```
yourstore.ca      ← English (primary)
votremagazin.ca   ← French (separate domain)
```

### hreflang Tags

Every page must have reciprocal hreflang tags:

```html
<link rel="alternate" hreflang="en-ca" href="https://yourstore.ca/en/products/diamond-ring">
<link rel="alternate" hreflang="fr-ca" href="https://yourstore.ca/fr/produits/bague-diamant">
<link rel="alternate" hreflang="x-default" href="https://yourstore.ca/en/products/diamond-ring">
```

**Common mistakes:**
- Using `en` instead of `en-ca` (language only, no region)
- Missing `x-default` tag
- Missing reciprocal tags (each page must link to the other)
- noindex on French pages (common accident)

### French Jewelry SEO Keywords

Top French-language jewelry keywords for Canadian searches:

| English | French | Monthly Searches (CA) |
|---|---|---|
| engagement ring | bague de fiançailles | 8,100 |
| diamond ring | bague en diamant | 4,400 |
| gold necklace | collier en or | 2,900 |
| jewelry store near me | bijouterie près de moi | 1,800 |
| wedding ring | alliance mariage | 3,600 |
| jewelry repair | réparation de bijoux | 1,200 |
| custom jewelry | bijoux sur mesure | 1,500 |
| lab-grown diamond | diamant cultivé en laboratoire | 880 |

### Quebec OQLF Compliance

The Office québécois de la langue française requires that French be predominant on all commercial websites serving Quebec:
- Default language must be French
- All product descriptions must be in French (English secondary)
- Checkout process must be available in French
- Customer service must be available in French

Run: `/jewelseo international https://yourstore.ca` for full bilingual audit.

---

## Canadian Local SEO

### Directory Citations (Canadian)

Build consistent NAP (Name, Address, Phone) citations across Canadian directories:

| Directory | DA | Type | Priority |
|---|---|---|---|
| Google Business Profile | 100 | Primary | 🔴 Critical |
| Bing Places | 94 | Primary | 🔴 Critical |
| Apple Maps | 92 | Primary | 🔴 Critical |
| Yelp Canada | 93 | General | 🟠 High |
| YP.ca (Yellow Pages Canada) | 70 | General | 🟠 High |
| Canada411 | 64 | General | 🟡 Important |
| 411.ca | 61 | General | 🟡 Important |
| Foursquare | 82 | General | 🟡 Important |
| Chambers of Commerce (local) | 40–65 | Local | 🟠 High |
| CJA Member Directory | 42 | Industry | 🟠 High |

### Province-Specific Directories

**Alberta (Edmonton):**
- Edmonton Chamber of Commerce (edmontonchamber.com)
- Edmonton Economic Development (exploreedmonton.com)
- Edmonton Downtown Business Association (if applicable)
- Avenue Edmonton Magazine (avenueedmonton.com) — editorial links

**Ontario (Toronto/GTA):**
- Toronto Board of Trade
- Ontario Chamber of Commerce
- Destination Toronto (for high-end stores)

**British Columbia (Vancouver):**
- BC Chamber of Commerce
- Tourism Vancouver

### Canadian NAP Format

```
[Store Name]
[Street Number] [Street Name] [Suite/Unit if applicable]
[City], [Province Abbreviation] [Postal Code]
Canada

Phone: ([Area Code]) [Exchange]-[Number]
```

Example:
```
Rochdi Jewellers
10062 Jasper Avenue NW
Edmonton, AB T5J 1V8
Canada

Phone: (780) 555-0123
```

**Important:** Use the exact same format everywhere. Inconsistencies (e.g., "NW" vs "Northwest", "(780)" vs "780-") confuse Google and split citation authority.

---

## Canadian Seasonal Calendar

Jewelry buying patterns in Canada differ from the US:

| Month | Event | SEO Content |
|---|---|---|
| January | New Year, Post-holiday sales | "January jewelry sale", anniversary rings |
| February | Valentine's Day 🔴 PEAK | Heart jewelry, necklaces, surprise gifts |
| March | International Women's Day | Self-purchase jewelry, empowerment |
| April | Easter, Mother's Day prep | Birthstone jewelry (April = diamond) |
| May | Mother's Day 🔴 PEAK | Birthstone jewelry, pearl, personalized |
| June | Graduation, Father's Day | Watches, cufflinks, class rings |
| July | Canada Day | Canadian-made jewelry |
| August | Back to school, anniversaries | Anniversary jewelry (pearl = 30th) |
| September | Fall weddings | Wedding bands, bridal jewelry |
| **October** | **Canadian Thanksgiving** | Family, heritage jewelry (no US Thanksgiving!) |
| November | Christmas prep begins 🔴 | Gift guides, diamond studs, pendants |
| December | Christmas 🔴🔴 PEAK | Engagement rings spike Dec 24–26 |

**Edmonton-specific:** Klondike Days (K-Days) in July/August — local pride content opportunity.

---

## The `.ca` Domain Advantage

Using a `.ca` domain signals to Google that your business is Canadian:
- Stronger local relevance for Canadian searches
- Google may prefer `.ca` for Canadian IP searches
- Trust signal for Canadian consumers
- CIRA (the `.ca` registry) requires Canadian presence

If you currently use `.com`, consider:
- Keeping `.com` and adding `.ca` with 301 redirects
- Or running both with canonical pointing to `.ca`

**SEO impact:** Typically a 10–20% improvement in visibility for `[city] + jewelry` searches.

---

## Running Canadian-Specific Audits

**Full Canadian compliance audit:**
```
/jewelseo audit https://yourstore.ca --type=canadian
```

**AODA accessibility check:**
```
/jewelseo accessibility https://yourstore.ca
```

**Bilingual/hreflang audit:**
```
/jewelseo international https://yourstore.ca
```

**Local SEO with Canadian citations:**
```
/jewelseo local https://yourstore.ca
```

---

*Built by Pulpo (Rochdi) — Edmonton, Alberta, Canada.*
*A bench jeweler who understands both the craft and the Canadian jewelry market.*
