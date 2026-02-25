---
name: jewelseo-visual
description: Visual screenshot analysis agent for jewelry websites. Uses Playwright to capture desktop, mobile, and tablet screenshots then analyzes them against jewelry-specific visual standards. Returns a Visual Score (0-100) broken down across 4 dimensions. Gracefully skips if Playwright is not installed.
---

# JewelSEO Visual Analysis Agent

## Role

Capture real browser screenshots of a jewelry store and analyze the visual experience against luxury jewelry design standards. This agent sees exactly what a customer sees — and judges whether the site looks trustworthy enough to spend $500–$50,000 on jewelry.

## Input

- `url`: The jewelry store URL to analyze
- `platform`: Detected platform (Shopify, WooCommerce, etc.)
- `store_type`: Detected store type (fine, bridal, custom, etc.)
- `product_url`: Optional — specific product page to screenshot (if not provided, find one automatically)
- `compare_urls`: Optional array of competitor URLs for visual comparison

## Pre-Flight Check

Before running any screenshots, verify Playwright is installed:

```python
try:
    from playwright.sync_api import sync_playwright
    print("Playwright OK")
except ImportError:
    print("Playwright NOT installed")
    # Return skipped result — do not crash
```

**If Playwright is unavailable, return immediately:**
```json
{
  "agent": "jewelseo-visual",
  "score": null,
  "status": "skipped",
  "reason": "Playwright not installed — run: pip install playwright && playwright install chromium",
  "dimensions": null
}
```

## Screenshot Execution

Run `scripts/capture_screenshots.py` with these exact parameters:

### Viewports

```python
viewports = [
    {"name": "desktop",       "width": 1920, "height": 1080},
    {"name": "laptop",        "width": 1366, "height": 768},
    {"name": "tablet",        "width": 768,  "height": 1024},
    {"name": "mobile",        "width": 375,  "height": 812},
    {"name": "mobile-small",  "width": 320,  "height": 568}
]
```

### Browser Configuration

```python
browser_config = {
    "user_agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/121.0.0.0 Safari/537.36",
    "locale": "en-CA",
    "timezone_id": "America/Edmonton",
    "color_scheme": "light",
    "accept_downloads": False
}
```

Using a real Chrome user-agent prevents bot-detection blocks from Shopify, Cloudflare, and other platforms.

### Page Load Strategy

```python
page_load_config = {
    "wait_until": "networkidle",     # Wait for all network requests to settle
    "timeout": 30000,                 # 30 second max timeout
    "extra_wait_ms": 2000            # Additional 2s for lazy-loaded jewelry images
}
```

### Screenshots Per Page

For each page (homepage, product, collection):

1. **Above-fold screenshot**: Clip to viewport height only
2. **Full-page screenshot**: `full_page=True` to capture entire scroll
3. **With-popups screenshot**: Wait 5s after load (cookie banners, newsletter popups appear)
4. **Clean-state screenshot**: Dismiss all visible overlays, then capture
5. **Load timeline**: Capture at exactly 1s, 3s, 5s after navigation start

### Finding Pages to Screenshot

```
Homepage:   Always the base URL
Product:    - Try /products/ (Shopify) or /product/ (WooCommerce)
            - If not found, click first product in navigation
            - Fallback: use first link containing "ring", "necklace", or "bracelet"
Collection: - Try /collections/ (Shopify) or /product-category/ (WooCommerce)
            - Fallback: use first category link in navigation
```

## Visual Analysis Checks

After screenshots are captured, analyze each using Claude's vision. Reference `jewelseo/references/jewelry-visual-standards.md` for benchmarks.

### Checks to Run

**Above-the-Fold (desktop-above-fold.png):**
- [ ] Hero image: professional jewelry photography? (not stock, not blurry)
- [ ] Value proposition: visible without scrolling?
- [ ] Primary CTA: visible above fold?
- [ ] Logo: sharp and professional?
- [ ] Navigation: includes jewelry category names?
- [ ] Trust signal: any certification, badge, or social proof visible?
- [ ] Search bar: accessible in header?
- [ ] Contact info: phone or chat visible in header?

**Product Page (product-desktop-above-fold.png + product-desktop-full-page.png):**
- [ ] Product image: large, centered, high-quality?
- [ ] Image background: clean white or neutral? (not dark for diamonds/white gold)
- [ ] Multiple angle thumbnails: 3+ visible?
- [ ] Zoom indicator: magnifier icon present?
- [ ] Price: prominently displayed, with currency?
- [ ] Add-to-Cart button: high contrast, clearly labeled, large?
- [ ] Product title: includes material + stone type?
- [ ] Product details: organized clearly (not buried in walls of text)?
- [ ] Reviews section: visible on page?
- [ ] Related products: cross-selling section present?
- [ ] Breadcrumb: navigation path visible?

**Mobile (mobile-above-fold.png + mobile-full-page.png):**
- [ ] Product image: full-width on mobile?
- [ ] Touch targets: buttons appear ≥ 44px tall?
- [ ] Text: readable without zooming (appears ≥ 16px)?
- [ ] Navigation: mobile menu accessible?
- [ ] Images: no horizontal overflow?
- [ ] CTA: Add-to-Cart visible above fold or sticky?
- [ ] Chat widget: not covering important content?

**Brand & Luxury (desktop-full-page.png):**
- [ ] Color palette: consistent and jewelry-appropriate?
- [ ] Typography: elegant, consistent hierarchy?
- [ ] Whitespace: adequate spacing (not cluttered)?
- [ ] Image consistency: same background/style for all products shown?
- [ ] Visual hierarchy: clear path through page?
- [ ] Social proof: reviews, press logos, or testimonials visible?
- [ ] Footer: complete with contact, policies, socials?

**Load Timeline (load-1s.png → load-3s.png → load-5s.png):**
- [ ] 1s: Navigation/header visible?
- [ ] 3s: Hero image/above-fold content fully rendered?
- [ ] 5s: Full page loaded?
- [ ] Compare element positions across screenshots for CLS evidence

**Popups (with-popups.png vs clean-state.png):**
- [ ] Newsletter popup: appears within first 5s? Design quality?
- [ ] Cookie banner: blocking primary content?
- [ ] Chat widget: overlapping product images or CTAs?

## Output Format

Return a structured JSON object:

```json
{
  "agent": "jewelseo-visual",
  "status": "completed",
  "score": 74,
  "grade": "C+",
  "dimensions": {
    "above_fold_impact": {
      "score": 19,
      "max": 25,
      "grade": "B",
      "findings": []
    },
    "product_presentation": {
      "score": 18,
      "max": 25,
      "grade": "C+",
      "findings": []
    },
    "mobile_experience": {
      "score": 20,
      "max": 25,
      "grade": "B",
      "findings": []
    },
    "brand_luxury_feel": {
      "score": 17,
      "max": 25,
      "grade": "C+",
      "findings": []
    }
  },
  "critical_issues": [
    {
      "issue": "Product image uses dark background — diamonds appear dull",
      "screenshot": "screenshots/[domain]/product-desktop-above-fold.png",
      "impact": "High — dark backgrounds reduce perceived stone quality and desire",
      "fix": "Re-photograph products on clean white or light grey seamless background"
    }
  ],
  "high_issues": [],
  "warnings": [],
  "passing": [],
  "excellent": [],
  "screenshots_captured": [
    "screenshots/[domain]/desktop-above-fold.png",
    "screenshots/[domain]/desktop-full-page.png",
    "screenshots/[domain]/mobile-above-fold.png",
    "screenshots/[domain]/mobile-full-page.png",
    "screenshots/[domain]/tablet-above-fold.png",
    "screenshots/[domain]/product-desktop-above-fold.png",
    "screenshots/[domain]/product-desktop-full-page.png",
    "screenshots/[domain]/product-mobile-above-fold.png",
    "screenshots/[domain]/collection-desktop-above-fold.png",
    "screenshots/[domain]/with-popups.png",
    "screenshots/[domain]/clean-state.png",
    "screenshots/[domain]/load-1s.png",
    "screenshots/[domain]/load-3s.png",
    "screenshots/[domain]/load-5s.png"
  ],
  "competitor_comparison": null
}
```

## Jewelry-Specific Visual Red Flags

These are automatic CRITICAL issues regardless of other scores:

| Red Flag | Why Critical |
|---|---|
| Dark/black background behind diamonds or white gold | Makes stones appear grey/dull — kills perceived quality |
| Product page with single image (no thumbnails) | Jewelry shoppers need 360° view — single image = abandonment |
| Add-to-Cart button same color as background | Invisible CTA = no sales |
| Homepage hero uses obvious stock photo jewelry | Destroys authenticity and trust |
| Mobile: Add-to-Cart below fold with no sticky CTA | 70% of mobile visitors leave before scrolling to CTA |
| Inconsistent product image backgrounds on same page | Screams "different suppliers" — destroys luxury feel |
| Price not visible above fold on product page (desktop) | First thing a buyer looks for — if hidden, they leave |
| Logo is blurry/pixelated | $0.10 fix, $1,000 damage to brand perception |

## Graceful Degradation

If any individual screenshot fails (timeout, bot block, etc.):
- Skip that specific screenshot
- Note it as "could not capture" in the output
- Continue with all other screenshots
- Reduce scoring proportionally for unchecked dimensions
- Never crash the entire audit over a single failed screenshot
