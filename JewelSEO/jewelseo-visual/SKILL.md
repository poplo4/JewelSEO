# JewelSEO Visual — Screenshot & Visual Analysis

**Sub-Skill:** jewelseo-visual
**Trigger:** `/jewelseo visual <url> [--compare] [--product <product-url>]`
**Requires:** Python 3.8+ with Playwright (`pip install playwright && playwright install chromium`)
**Output:** VISUAL-REPORT.md + screenshots/ folder
**Visual Score:** 0–100 across 4 dimensions (25 pts each)

---

## ROLE

Perform a complete visual audit of a jewelry website using real browser screenshots via Playwright. Capture how the site actually looks to customers — desktop, mobile, tablet — and analyze it against jewelry-specific visual standards.

This closes the gap between technical SEO and the actual customer experience. A site can score 90/100 on technical SEO and still look cheap, cluttered, or untrustworthy. This sub-skill catches that.

---

## PREREQUISITES

### Check Playwright Availability

Before running, verify Playwright is installed:

```python
# Run: python scripts/capture_screenshots.py --check
# If it outputs "Playwright OK" → proceed
# If it outputs "Playwright NOT installed" → output skip message and stop gracefully
```

**If Playwright is NOT installed, output this message and stop:**

```
⚠️  jewelseo-visual requires Playwright to take screenshots.

Install it with:
  pip install playwright
  playwright install chromium

Then re-run: /jewelseo visual https://yourstore.com

Skipping visual analysis — all other audit scores are unaffected.
```

**Do NOT crash the full audit if visual is unavailable. Return a score of null for this category.**

---

## EXECUTION FLOW

### Step 1 — Screenshot Capture

Run `scripts/capture_screenshots.py` with the target URL.

This script captures screenshots at 5 viewports:

| Viewport | Width × Height | Purpose |
|---|---|---|
| Desktop | 1920 × 1080 | Primary desktop experience |
| Laptop | 1366 × 768 | Most common laptop resolution |
| Tablet | 768 × 1024 | iPad portrait |
| Mobile | 375 × 812 | iPhone 14 standard |
| Mobile Small | 320 × 568 | iPhone SE — smallest common screen |

For each viewport, capture:
1. **Above-the-fold** — viewport screenshot only (what visitor sees first without scrolling)
2. **Full-page** — complete scrolled screenshot

**Page types to capture:**
- Homepage (above-fold + full page)
- A product page (above-fold + full page) — use first product found in navigation
- A collection/category page (above-fold + full page)
- Page at 1s, 3s, 5s load intervals (for CLS/loading experience)
- Page WITH cookie banners/popups (wait 4s after load)
- Page after popup dismissal (clean state)

**Output folder structure:**
```
screenshots/
└── [domain-name]/
    ├── desktop-above-fold.png
    ├── desktop-full-page.png
    ├── laptop-above-fold.png
    ├── laptop-full-page.png
    ├── tablet-above-fold.png
    ├── tablet-full-page.png
    ├── mobile-above-fold.png
    ├── mobile-full-page.png
    ├── mobile-small-above-fold.png
    ├── product-desktop-above-fold.png
    ├── product-desktop-full-page.png
    ├── product-mobile-above-fold.png
    ├── collection-desktop-above-fold.png
    ├── collection-desktop-full-page.png
    ├── with-popups.png
    ├── clean-state.png
    ├── load-1s.png
    ├── load-3s.png
    └── load-5s.png
```

### Step 2 — Visual Analysis

Analyze each screenshot using Claude's vision capabilities. Load `references/jewelry-visual-standards.md` before analyzing.

---

## ANALYSIS FRAMEWORK

### DIMENSION 1: Above-the-Fold Impact (25 points)

**What visitors see in the first 3 seconds without scrolling.**

Use `desktop-above-fold.png` and `mobile-above-fold.png`.

| Check | Points | PASS Criteria | FAIL Criteria |
|---|---|---|---|
| Hero image quality | 5 | High-res, professional jewelry photography, sharp, well-lit | Blurry, stock-looking, pixelated, stretched |
| Value proposition visible | 4 | Clear statement of what store offers is readable above fold | No headline, generic text, can't identify it's a jewelry store |
| Primary CTA visible | 4 | Shop Now / Browse / Book visible without scrolling | CTA is below fold or invisible |
| Logo clarity | 3 | Logo is sharp, legible, brand-appropriate | Logo is blurry, too small, pixelated |
| Navigation structure | 3 | Jewelry categories in nav (Rings, Necklaces, etc.) | No jewelry categories, generic labels |
| Trust signal above fold | 3 | Certification badge, "GIA Certified", "Free Shipping", "CJA Member" | No trust signals visible |
| Search bar visibility | 2 | Search is accessible in header | Search is hidden or not present |
| Contact/phone in header | 1 | Phone number or contact visible in header | No contact info in header |

**PASS thresholds:**
- ⭐ Excellent: 23–25 pts
- 🟢 Good: 18–22 pts
- 🟡 Warning: 13–17 pts
- 🟠 High: 8–12 pts
- 🔴 Critical: 0–7 pts

---

### DIMENSION 2: Product Page Presentation (25 points)

**How products are shown — the direct driver of purchase decisions.**

Use `product-desktop-above-fold.png`, `product-desktop-full-page.png`, `product-mobile-above-fold.png`.

| Check | Points | PASS Criteria | FAIL Criteria |
|---|---|---|---|
| Product image size | 4 | Hero image is large (≥50% of viewport width), centered | Small image, thumbnail-sized |
| Image quality | 4 | High-res, professional, clean white/neutral background | Blurry, busy background, inconsistent |
| Multiple angle thumbnails | 3 | Thumbnail strip shows 3+ angles (front, side, detail, worn) | Single image only |
| Zoom indicator | 2 | Magnifier icon or "Hover to zoom" text visible | No zoom capability shown |
| Price prominence | 3 | Price is large, easy to read, prominently placed | Price is small, hidden, or hard to find |
| Add-to-Cart button | 4 | Button is high-contrast, clearly labeled, large enough | Button blends in, too small, poor contrast |
| Product title quality | 2 | Title includes material + stone (e.g., "14K White Gold Diamond Ring") | Just a model number or generic name |
| Product details clarity | 2 | Metal, stone, size clearly organized | Details buried in text wall |
| Reviews/social proof | 1 | Reviews section or star rating visible | No reviews visible |
| Related products shown | 1 | "You may also like" or similar section present | No cross-selling visible |

**Jewelry-specific FAIL flags:**
- 🔴 CRITICAL: Product image background is dark/black for diamond or white gold jewelry (makes stones look dull)
- 🟠 HIGH: No thumbnail gallery (single-image product pages lose 40%+ of jewelry shoppers)
- 🟠 HIGH: Add-to-Cart button is the same color as the background (invisible)
- 🟡 WARNING: Price is displayed without currency symbol (CAD? USD? Confusing for Canadian stores)

---

### DIMENSION 3: Mobile Experience (25 points)

**Mobile now accounts for 60%+ of jewelry browsing. Desktop buying still dominates, but mobile discovery is critical.**

Use `mobile-above-fold.png`, `mobile-full-page.png`, `product-mobile-above-fold.png`.

| Check | Points | PASS Criteria | FAIL Criteria |
|---|---|---|---|
| Mobile product image | 5 | Full-width image on mobile, fills screen | Small or uncropped desktop image |
| Touch target size | 4 | Buttons ≥ 44×44px, clearly tappable | Small buttons, links too close together |
| Text readability | 4 | Body text ≥ 16px, no horizontal scrolling needed | Text too small, user must zoom |
| Mobile navigation | 3 | Hamburger or accessible menu works, jewelry categories reachable | No mobile nav, broken menu |
| Image viewport fit | 3 | Images don't overflow viewport width | Horizontal scroll due to wide images |
| Load performance feel | 3 | Content visible within 3s (test 1s/3s screenshots) | Blank screen at 3s, heavy skeleton |
| Mobile CTA size | 2 | Add to Cart button is thumb-friendly, full-width | Tiny button, hard to tap |
| Sticky header behavior | 1 | Sticky header doesn't cover product content | Sticky header overlaps important content |

**Mobile FAIL flags:**
- 🔴 CRITICAL: Product image is not full-width on mobile (jewelry must fill the screen to drive desire)
- 🔴 CRITICAL: Add-to-Cart button is below the fold on mobile without sticky CTA (kills conversion)
- 🟠 HIGH: Font size < 14px anywhere in product description
- 🟡 WARNING: Chat widget covers bottom CTA on mobile

**Mobile Small Check (320px — iPhone SE):**
Run same checks at `mobile-small-above-fold.png`. Flag any elements that overflow at 320px width.

---

### DIMENSION 4: Brand & Luxury Feel (25 points)

**Does this site look like a place where someone would spend $500–$50,000 on jewelry?**

Use `desktop-full-page.png`, `desktop-above-fold.png`.
Load `references/jewelry-visual-standards.md` for benchmark comparisons.

| Check | Points | PASS Criteria | FAIL Criteria |
|---|---|---|---|
| Color palette | 5 | Consistent, jewelry-appropriate colors (see standards file) | Neon, clashing, inconsistent, childish |
| Typography | 4 | Elegant serif or clean sans-serif, consistent hierarchy | Comic Sans, too many font types, inconsistent sizes |
| Whitespace / breathing room | 4 | Adequate spacing between elements — luxury = space | Cluttered, text/images jammed together |
| Image consistency | 4 | All product images: same background, same lighting, same style | Mixed backgrounds, some blurry, inconsistent |
| Visual hierarchy | 3 | Clear path: hero → categories → featured → trust → footer | No clear flow, everything fights for attention |
| Homepage social proof | 2 | Press logos, testimonials, or review count visible | No social proof visible anywhere |
| Footer completeness | 2 | Footer has: contact, policies, social links, payment icons | Empty footer or missing essentials |
| Overall luxury feel | 1 | Looks like a site where you'd comfortably spend $1,000+ | Looks like a budget site, generic template |

**Brand FAIL flags:**
- 🔴 CRITICAL: Multiple different background colors for product images on same page (inconsistency destroys trust)
- 🟠 HIGH: No whitespace between sections — everything looks cramped
- 🟠 HIGH: Homepage hero uses a stock photo that's clearly not the store's own jewelry
- 🟡 WARNING: Pixel logo (not vector) that looks blurry on retina screens
- 🟡 WARNING: Default theme colors not customized (Shopify "Dawn" beige/black out-of-box)

---

## POPUP & OVERLAY ANALYSIS

Use `with-popups.png` and `clean-state.png`.

| Issue | Severity | Check |
|---|---|---|
| Newsletter popup blocks content | 🔴 Critical | If popup appears immediately (<2s) and covers >50% of screen |
| Cookie banner blocks CTA | 🟠 High | If cookie bar pushes Add-to-Cart below fold |
| Chat widget overlaps product image | 🟠 High | If chat icon is in bottom-right AND product thumbnails are also bottom-right |
| Popup after 5s (acceptable timing) | 🟡 Warning | Note the popup, assess design quality |
| Exit-intent popup only | 🟢 Good | Popup only triggers on mouse-out — non-intrusive |
| No popups at all | ⭐ Excellent | Clean experience; note missing email capture opportunity |

---

## LOAD TIMELINE ANALYSIS

Compare `load-1s.png` → `load-3s.png` → `load-5s.png`.

| Timing | Expected | Issues |
|---|---|---|
| 1s | Navigation visible, hero image starting to appear | Blank white page at 1s = TTFB problem |
| 3s | Full above-fold content visible | Still loading at 3s = LCP problem |
| 5s | Full page loaded, images sharp | Still loading at 5s = critical performance issue |

**CLS Detection:** Compare positions of elements across screenshots. If buttons, text, or images visibly SHIFT between screenshots, flag as CLS issue with screenshot evidence.

---

## TABLET ANALYSIS

Use `tablet-above-fold.png`, `tablet-full-page.png`.

| Check | PASS | FAIL |
|---|---|---|
| Layout adaptation | Uses 2-3 column grid for products | Stretched mobile layout or squished desktop |
| Image sharpness | Images sharp at 768px | Blurry or pixelated at tablet |
| Navigation | Full nav or a compact nav works | Hamburger designed for mobile only, hard on tablet |
| Product grid | 2-3 products per row | 1 per row (wasted space) or 4+ (too cramped) |

---

## DARK MODE CHECK

If the homepage detects dark mode preference:
1. Take a screenshot with `prefers-color-scheme: dark` set in Playwright
2. Verify: diamonds still visible? Text readable? Brand colors maintained?
3. Flag if dark mode makes white gold or diamond jewelry invisible against dark backgrounds

---

## COMPETITOR VISUAL COMPARISON (--compare flag)

When `/jewelseo visual --compare https://yourstore.com` is run:

1. Identify top 2–3 local/national competitors from domain and keywords
2. Take `desktop-above-fold.png` for each competitor
3. Generate side-by-side comparison analysis:

```
VISUAL COMPARISON: yourstore.com vs. competitor1.com vs. competitor2.com

| Aspect | Your Store | Competitor 1 | Competitor 2 |
|---|---|---|---|
| Hero image quality | [score] | [score] | [score] |
| CTA visibility | [score] | [score] | [score] |
| Brand/luxury feel | [score] | [score] | [score] |
| Mobile experience | [score] | [score] | [score] |
| Overall visual impression | [score] | [score] | [score] |

VERDICT: [Which site would a customer most trust to buy $1,000+ jewelry from? Why?]
```

---

## SCORING

```
Visual Score = (ATF_Impact/25 × 25) + (Product_Presentation/25 × 25) +
               (Mobile_Experience/25 × 25) + (Brand_Luxury_Feel/25 × 25)

Max score: 100
```

| Score | Grade | Meaning |
|---|---|---|
| 90–100 | A | Exceptional visual experience — luxury jewelry brand level |
| 80–89 | B | Strong — minor visual improvements needed |
| 70–79 | C | Average — noticeable visual issues affecting trust |
| 60–69 | D | Below average — visual issues are costing conversions |
| Below 60 | F | Critical — site does not look trustworthy for jewelry |

---

## OUTPUT — VISUAL-REPORT.md

```markdown
# 💎 JewelSEO Visual Audit Report
**Site:** [URL]
**Date:** [DATE]
**Visual Score:** [XX]/100 ([Grade])

---

## Visual Health Score

| Dimension | Score | Grade |
|---|---|---|
| Above-the-Fold Impact | [XX]/25 | [X] |
| Product Presentation | [XX]/25 | [X] |
| Mobile Experience | [XX]/25 | [X] |
| Brand & Luxury Feel | [XX]/25 | [X] |
| **TOTAL** | **[XX]/100** | **[X]** |

---

## Screenshots Captured

| Screenshot | File | Notes |
|---|---|---|
| Desktop Above-Fold | screenshots/[domain]/desktop-above-fold.png | |
| Desktop Full Page | screenshots/[domain]/desktop-full-page.png | |
| Mobile Above-Fold | screenshots/[domain]/mobile-above-fold.png | |
| Mobile Full Page | screenshots/[domain]/mobile-full-page.png | |
| Product Page (Desktop) | screenshots/[domain]/product-desktop-above-fold.png | |
| Product Page (Mobile) | screenshots/[domain]/product-mobile-above-fold.png | |
| With Popups | screenshots/[domain]/with-popups.png | |
| Load at 1s | screenshots/[domain]/load-1s.png | |

---

## Findings

### 🔴 Critical Visual Issues
[Each issue with screenshot reference + specific fix]

### 🟠 High Visual Issues
[Each issue with screenshot reference + specific fix]

### 🟡 Visual Warnings
[Each issue with specific fix]

### 🟢 Visual Strengths
[What is working well visually]

---

## Detailed Analysis

### Above-the-Fold Analysis
[Analysis of desktop-above-fold.png and mobile-above-fold.png]

### Product Page Visual Analysis
[Analysis of product screenshots]

### Mobile Experience Analysis
[Analysis of mobile screenshots]

### Brand & Luxury Feel Analysis
[Analysis with comparison to jewelry-visual-standards.md benchmarks]

### Popup & Overlay Analysis
[Comparison of with-popups.png vs clean-state.png]

### Load Timeline
[Comparison of load-1s, load-3s, load-5s screenshots]

---

## Top 5 Visual Quick Wins

1. [Highest-impact visual fix] — Estimated impact: [High/Medium/Low]
2. [Second fix]
3. [Third fix]
4. [Fourth fix]
5. [Fifth fix]
```

---

## INTEGRATION WITH FULL AUDIT

When called from `/jewelseo audit`, this skill runs as Agent 11. If Playwright is unavailable, it returns:
```json
{
  "agent": "jewelseo-visual",
  "score": null,
  "status": "skipped",
  "reason": "Playwright not installed",
  "install_command": "pip install playwright && playwright install chromium"
}
```

The full audit score is calculated without the Visual Design category if this agent is skipped, and a note is added to the report.

---

## CANADIAN CONTEXT

For Canadian stores (`.ca` domain or Canadian address detected):
- Screenshot the Google Business Profile panel that appears for brand searches (brand trust signal)
- Verify that trust signals visible above-fold are relevant to Canadian shoppers (Interac logo, CJA badge)
- Check that pricing shows CAD currency label clearly (not ambiguous "$")
- For bilingual stores: take above-fold screenshots for both `/en/` and `/fr/` versions

---

*JewelSEO v1.1.0 — jewelseo-visual sub-skill*
*Powered by Playwright — Jewelry visual standards from jewelry-visual-standards.md*
