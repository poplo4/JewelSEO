# JewelSEO Scoring System

> How the Jewelry SEO Health Score is calculated.

---

## Overview

Every JewelSEO audit produces a **Jewelry SEO Health Score** from 0–100. This is a weighted composite score across up to 12 categories, designed specifically for jewelry retail. When Playwright is installed, the Visual Design & UX category is included (12 categories). Without Playwright, its 8% weight is redistributed proportionally across the other 11 categories.

```
╔══════════════════════════════════════════════╗
║  💎 JewelSEO Full Audit — yourstore.ca       ║
║  Store Type: Fine Jewelry | Platform: Shopify ║
╠══════════════════════════════════════════════╣
║  Overall Score: 73/100 (C+)                  ║
║  ████████████████████░░░░░░░░░░ 73%          ║
╠══════════════════════════════════════════════╣
║  Product Pages & Schema   62/100  🟡         ║
║  Technical SEO            81/100  🟢         ║
║  Content & E-E-A-T        68/100  🟡         ║
║  Image Optimization       55/100  🟠         ║
║  Visual Design & UX       70/100  🟡         ║
║  Local SEO                88/100  🟢         ║
║  AI/GEO Visibility        45/100  🔴         ║
║  Trust & Security         79/100  🟢         ║
║  Accessibility            72/100  🟡         ║
║  Backlinks                61/100  🟡         ║
║  Platform-Specific        77/100  🟢         ║
║  Social/OG                55/100  🟠         ║
╚══════════════════════════════════════════════╝
```

---

## Grade Scale

| Score Range | Grade | Meaning |
|---|---|---|
| 90–100 | A+ / A | Jewelry SEO Excellence — Industry Leader |
| 80–89 | B+ / B | Strong — Minor optimizations needed |
| 70–79 | C+ / C | Average — Significant room for improvement |
| 60–69 | D+ / D | Below Average — Major issues need attention |
| Below 60 | F | Critical — Immediate action required |

**Grade boundaries:**
- A+: 95–100 &nbsp; A: 90–94
- B+: 85–89 &nbsp; B: 80–84
- C+: 75–79 &nbsp; C: 70–74
- D+: 65–69 &nbsp; D: 60–64
- F: 0–59

---

## Category Weights

### With Playwright (12 categories — Visual included)

| Category | Weight | Why This Weight |
|---|---|---|
| Product Pages & Schema | **16%** | Products are the highest-value pages for jewelry stores; schema enables rich results |
| Technical SEO | **14%** | Foundation — technical issues block everything else |
| Content & E-E-A-T | **13%** | Google's primary quality signal for YMYL (Your Money or Your Life) categories |
| Image Optimization | **11%** | Jewelry is highly visual; image search is a major traffic source |
| Visual Design & UX | **8%** | Above-the-fold impact, product presentation, mobile experience, brand feel |
| Local SEO | **9%** | Most jewelry purchases involve a local store or at least local trust |
| AI/GEO Visibility | **7%** | Growing rapidly; AI Overviews now appear for 15%+ of jewelry searches |
| Trust & Security | **7%** | High-value purchases require high trust; YMYL category has elevated standards |
| Accessibility | **5%** | Legal requirement in Ontario (AODA); also affects crawlability |
| Backlinks | **5%** | Authority signal; especially important for competitive jewelry terms |
| Platform-Specific | **3%** | Platform issues (Shopify duplicate content, etc.) affect base rankings |
| Social/OG | **2%** | Social signals + rich sharing appearance in social feeds |

**Formula (with Playwright):**
```
Overall Score = (Product × 0.16) + (Technical × 0.14) + (Content × 0.13) +
                (Images × 0.11) + (Visual × 0.08) + (Local × 0.09) +
                (GEO × 0.07) + (Trust × 0.07) + (Accessibility × 0.05) +
                (Backlinks × 0.05) + (Platform × 0.03) + (Social × 0.02)
```

### Without Playwright (11 categories — Visual 8% redistributed)

| Category | Weight |
|---|---|
| Product Pages & Schema | **17.4%** |
| Technical SEO | **15.2%** |
| Content & E-E-A-T | **14.1%** |
| Image Optimization | **12.0%** |
| Local SEO | **9.8%** |
| AI/GEO Visibility | **7.6%** |
| Trust & Security | **7.6%** |
| Accessibility | **5.4%** |
| Backlinks | **5.4%** |
| Platform-Specific | **3.3%** |
| Social/OG | **2.2%** |

*Redistribution formula: `new_weight = old_weight × (100 / 92)`*

---

## Severity Colors

Used for individual issues throughout all reports:

| Color | Label | Action Timeline | Meaning |
|---|---|---|---|
| 🔴 | Critical | Immediately | Blocking rankings, causing penalties, or costing significant traffic now |
| 🟠 | High | This week | Significant opportunity or issue with measurable traffic impact |
| 🟡 | Warning | This month | Moderate issue; fixing will improve performance |
| 🟢 | Good | Maintain | Working correctly; monitor to ensure it stays this way |
| ⭐ | Excellent | Reference | Best-in-class implementation; use as a model for other areas |

---

## Category Scoring Details

### Product Pages & Schema (16%)

Evaluates all product-related SEO signals. Score components:

| Check | Points | Notes |
|---|---|---|
| Product schema present | 20 | Zero points if absent |
| Schema completeness | 15 | material, color, pattern, additionalProperty |
| Jewelry-specific properties | 10 | karat, stone type, cut, certification |
| Product title formula | 10 | Metal + Stone + Style + Type + Brand |
| H1 alignment with title | 5 | Should match or be close variant |
| Description uniqueness | 15 | Not a verbatim supplier feed copy |
| Description length | 5 | 300+ words for key products |
| Pricing schema (offers) | 5 | Price, currency, availability |
| Return/shipping schema | 5 | MerchantReturnPolicy, OfferShippingDetails |
| Review/rating schema | 10 | AggregateRating with reviewCount |

### Technical SEO (14%)

| Check | Points |
|---|---|
| LCP < 2.5s | 15 |
| INP < 200ms | 15 |
| CLS < 0.1 | 15 |
| HTTPS + valid SSL | 10 |
| No critical crawl errors | 10 |
| Mobile-friendly | 10 |
| Canonical tags correct | 10 |
| robots.txt correct | 5 |
| TTFB < 800ms | 5 |
| Security headers present | 5 |

### Content & E-E-A-T (13%)

| Dimension | Points | Examples |
|---|---|---|
| Experience signals | 25 | Bench photos, workshop content, "how we made this" |
| Expertise signals | 25 | GIA certs displayed, staff bios, gemology credentials |
| Authoritativeness | 25 | CJA membership, press, awards, industry associations |
| Trustworthiness | 25 | SSL, transparent policies, conflict-free statement, certifications |

Educational content bonus:
- Diamond guide: +5
- Metal types guide: +3
- Ring sizing guide: +3
- Care instructions: +3
- FAQ page: +5
- Custom process page: +3

### Image Optimization (11%)

| Check | Points |
|---|---|
| All product images have alt text | 30 |
| Alt text follows jewelry formula | 15 |
| Images ≥ 1000×1000px | 20 |
| WebP format used | 10 |
| Lazy loading implemented | 10 |
| Image sitemap present | 5 |
| File naming is keyword-rich | 5 |
| Pinterest vertical image exists | 5 |

### Visual Design & UX (8%)

*Requires Playwright. If Playwright is not installed, this category is skipped and its weight is redistributed.*

| Dimension | Points | What It Measures |
|---|---|---|
| Above-the-Fold Impact | 25 | Hero image quality, CTA visibility, value proposition clarity |
| Product Presentation | 25 | Image zoom, gallery layout, product info prominence |
| Mobile Experience | 25 | Touch targets, hamburger menu, mobile CTA, responsive layout |
| Brand & Luxury Feel | 25 | Typography, whitespace, color palette, visual hierarchy |

Fail flags (score capped at 40 if triggered):
- Popup covers >50% of ATF within 3 seconds
- CLS > 0.25 during load timeline
- No product images visible without scrolling on mobile

### Local SEO (9%)

| Check | Points |
|---|---|
| GBP claimed and verified | 20 |
| GBP completeness (all fields) | 20 |
| NAP consistent across 13 directories | 15 |
| LocalBusiness/JewelryStore schema | 15 |
| Review count > 50 | 10 |
| Average rating ≥ 4.5 | 10 |
| Review response rate > 80% | 5 |
| Local landing page exists | 5 |

*(Only applies to physical store locations. Online-only stores get a fixed 50/100 for this category)*

### AI/GEO Visibility (7%)

| Check | Points |
|---|---|
| FAQ page with direct answers | 25 |
| AI crawlers not blocked | 20 |
| Content uses Answer First format | 15 |
| Entity clarity (name/location clear) | 15 |
| llms.txt file present | 10 |
| Comparison content (lab vs natural, etc.) | 10 |
| Appears in AI Overviews (spot check) | 5 |

### Trust & Security (7%)

| Category | Points |
|---|---|
| SSL A-rating (SSL Labs) | 15 |
| Security badges visible | 10 |
| Certifications displayed (GIA, AGS, CJA) | 15 |
| Return policy (clear, prominent) | 10 |
| Shipping policy | 10 |
| Privacy policy (PIPEDA compliant for CA) | 10 |
| Contact info (phone + address + hours) | 10 |
| Social proof (reviews, press) | 10 |
| Ethical sourcing statement | 5 |
| Financial trust (financing, price match) | 5 |

### Accessibility (5%)

| Check | Points |
|---|---|
| All images have alt text | 20 |
| Color contrast AA compliant | 20 |
| Keyboard navigation works | 15 |
| Form labels present | 15 |
| Skip navigation link | 10 |
| ARIA labels on interactive elements | 10 |
| Video captions | 5 |
| Reduced motion support | 5 |

### Backlinks (5%)

| Check | Points |
|---|---|
| Domain Authority > 20 | 20 |
| Referring domains > 50 | 20 |
| No toxic backlinks | 20 |
| Industry-relevant links (jewelry, wedding) | 20 |
| Competitor comparison (relative score) | 20 |

### Platform-Specific (3%)

**Shopify:**
- No dual URL duplicate content: 40 pts
- Collection filter canonicals: 20 pts
- Image CDN optimization: 20 pts
- Shopify Markets setup (if multilingual): 20 pts

**WooCommerce:**
- Yoast/RankMath configured: 30 pts
- No WordPress default URLs: 30 pts
- Product category SEO: 20 pts
- Page speed optimization: 20 pts

### Social/OG (2%)

| Check | Points |
|---|---|
| og:title on all pages | 20 |
| og:description on all pages | 20 |
| og:image on all pages (1200×630px) | 20 |
| Twitter Card tags | 15 |
| Pinterest Rich Pins enabled | 15 |
| VideoObject schema (if videos present) | 10 |

---

## Benchmarks

### Industry Average Scores (Jewelry Retail)

Based on audits of 50+ jewelry stores:

| Category | Bottom 25% | Average | Top 25% |
|---|---|---|---|
| Overall | < 45 | 58 | > 72 |
| Product Pages & Schema | < 30 | 48 | > 68 |
| Technical SEO | < 55 | 67 | > 80 |
| Content & E-E-A-T | < 35 | 52 | > 70 |
| Image Optimization | < 30 | 50 | > 72 |
| Local SEO | < 40 | 62 | > 82 |
| AI/GEO Visibility | < 15 | 28 | > 50 |
| Trust & Security | < 50 | 68 | > 84 |

*Note: AI/GEO scores are low industry-wide — this is the biggest growth opportunity.*

### Score Interpretation

- **Score < 40:** Significant technical and content issues. Focus on critical fixes first (schema, technical, images).
- **Score 40–60:** Foundation is there but major gaps exist. Content and local SEO likely biggest opportunities.
- **Score 60–75:** Solid base. Focus on competitive differentiation — GEO, supplier content, backlinks.
- **Score 75–85:** Strong performance. Fine-tune schema, expand content, build authority.
- **Score > 85:** Industry leader. Focus on maintaining advantage and emerging opportunities (AI search).

---

*See also: [Commands Reference](commands-reference.md) | [Getting Started](getting-started.md)*
