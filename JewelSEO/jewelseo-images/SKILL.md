# JewelSEO — Image Optimization Expert

**Sub-Skill:** jewelseo-images
**Trigger:** `/jewelseo images <url>`
**Reference Files:** jewelry-image-standards.md
**Output:** Image optimization audit report + alt text generation + image sitemap entries

---

## OVERVIEW

Jewelry images are THE most important visual element for e-commerce conversion and SEO. A poorly optimized image costs both Google rankings and sales. This sub-skill analyzes every image aspect: file names, format, alt text, dimensions, and Visual Search optimization.

---

## CHECKS

### 1. File Name Analysis

**Check 1.1 — Descriptive File Names**
- PASS: Files named descriptively: `14k-white-gold-diamond-solitaire-ring-front.jpg`
- FAIL: Camera/upload names: `IMG_4523.jpg`, `DSC00234.jpg`, `product1.jpg`, `p-39281.jpg`
- FAIL: SKU-based names: `SKU-WG14D100.jpg`

**File Name Formula:**
```
[karat]-[metal-color]-[metal-type]-[stone]-[product-type]-[view].jpg
Examples:
14k-white-gold-round-diamond-engagement-ring-front.jpg
sterling-silver-pearl-drop-earrings-side.jpg
18k-rose-gold-ruby-tennis-bracelet-detail.jpg
platinum-cushion-sapphire-halo-ring-worn.jpg
```

### 2. Alt Text Analysis

**Check 2.1 — Alt Text Present**
- PASS: Every product image has alt text
- FAIL: Any product image missing alt text

**Check 2.2 — Alt Text Quality**
- PASS: Alt includes material + stone + type + view/context
  - `alt="14K white gold 1ct round diamond solitaire engagement ring, front view"`
  - `alt="Sterling silver amethyst pendant necklace worn on model, lifestyle photo"`
- WARNING: Alt text present but generic (`alt="ring"`, `alt="jewelry"`)
- FAIL: Alt text is filename, SKU, or URL

**Check 2.3 — Decorative Image Alt Text**
- PASS: Decorative images (borders, dividers, icons) have `alt=""`
- FAIL: Decorative images have descriptive alt text (keyword stuffing)

**Check 2.4 — Alt Text Length**
- PASS: 10–125 characters
- WARNING: Over 125 characters (screen readers truncate)
- FAIL: Under 10 characters (too brief to be useful)

### 3. Image Dimensions

**Check 3.1 — Minimum Resolution for Zoom**
- PASS: Product images minimum 1000×1000px
- WARNING: 800–999px (acceptable but not ideal for zoom)
- FAIL: Under 800px (insufficient for jewelry detail)

**Check 3.2 — Aspect Ratio Consistency**
- PASS: All product images use consistent aspect ratio (1:1 square recommended)
- WARNING: Mixed aspect ratios causing layout shift
- FAIL: Images stretch or cause CLS > 0.1

**Check 3.3 — Lifestyle Image Dimensions**
- PASS: Lifestyle/worn images minimum 1200px wide
- FAIL: Lifestyle images under 800px

### 4. Image Format & Compression

**Check 4.1 — Modern Format Used**
- PASS: WebP or AVIF served with JPEG fallback via `<picture>` element
- WARNING: JPEG only (acceptable but not optimal)
- FAIL: PNG for photographs (huge file sizes, no quality benefit)
- FAIL: BMP, TIFF, or GIF for static product images

**Check 4.2 — File Size Appropriate**
- PASS: Product images under 200KB (WebP), under 300KB (JPEG)
- WARNING: 200–400KB (WebP) / 300–500KB (JPEG)
- FAIL: Over 500KB per image (devastating for Core Web Vitals)
- NOTE: For jewelry, quality matters more — do not compress aggressively at expense of detail

**Check 4.3 — Responsive Images (srcset)**
- PASS: `srcset` attribute present with multiple sizes
- FAIL: Single image served to all devices

### 5. Lazy Loading

**Check 5.1 — Lazy Loading Implementation**
- PASS: `loading="lazy"` on all below-the-fold images
- PASS: `loading="eager"` (or no attribute) on above-the-fold hero/first images
- FAIL: `loading="lazy"` on hero/LCP image (causes poor LCP score!)
- FAIL: No lazy loading at all

**Check 5.2 — Image Dimensions in HTML**
- PASS: `width` and `height` attributes set on all `<img>` tags
- FAIL: Missing dimensions (causes layout shift = CLS issues)

### 6. Image Count & Variety

**Check 6.1 — Multiple Images Per Product**
- PASS: 3+ images (front, side/angle, detail/macro, optionally lifestyle)
- WARNING: 2 images
- FAIL: Single image only

**Check 6.2 — Image Types Present**
- PASS: Product-on-white AND lifestyle/worn images both present
- WARNING: Only product-on-white (clinical, lower conversion)
- FAIL: Low quality or dark images

**Check 6.3 — 360° View or Video**
- PASS: 360° spin or product video available
- WARNING: No 360° or video (competitive disadvantage for high-ticket items)

**Check 6.4 — Macro/Detail Shots**
- PASS: Close-up image showing stone quality, setting detail, hallmark
- FAIL: No detail shots (jewelry buyers scrutinize quality closely)

### 7. Visual Search Optimization (Google Lens)

**Check 7.1 — Clean Background for Product Shots**
- PASS: Primary product shot on clean white/off-white background
- FAIL: Cluttered or dark backgrounds on primary product image

**Check 7.2 — Product Fills Frame**
- PASS: Product takes up 80%+ of the image frame
- FAIL: Product is small in a large empty space

**Check 7.3 — Image Indexed in Google**
- PASS: Images appear in Google Image Search for brand/product queries
- FAIL: Images not indexed (check robots.txt, X-Robots-Tag: noindex on images)

### 8. Pinterest Optimization

**Check 8.1 — Pinterest-Optimized Images Exist**
- PASS: Vertical images (2:3 ratio, e.g., 800×1200px) exist for Pinterest sharing
- WARNING: Only horizontal or square images (underperform on Pinterest)
- FAIL: No vertical format images

**Check 8.2 — Pinterest Rich Pins**
- PASS: Open Graph meta tags present enabling Pinterest Rich Pins
- FAIL: No OG tags

### 9. Image Sitemap

**Check 9.1 — Image Sitemap Exists**
- PASS: Sitemap contains `<image:image>` entries for product images
- FAIL: No image sitemap

**Check 9.2 — Image Sitemap Coverage**
- PASS: All product images appear in sitemap
- WARNING: Only partial coverage

### 10. EXIF Data

**Check 10.1 — EXIF Data Stripped**
- PASS: Product images have EXIF data removed (privacy + file size)
- WARNING: EXIF data present (may contain GPS coordinates, device info)

### 11. Social Sharing Images

**Check 11.1 — OG Image Set**
- PASS: og:image meta tag set to high-quality product image (min 1200×630px)
- FAIL: No og:image (social shares show broken/generic image)

**Check 11.2 — Twitter Card Image**
- PASS: twitter:image set appropriately
- FAIL: No twitter:image

---

## GENERATED OUTPUT

### 1. Alt Text Generation

For every image without proper alt text, generate using the formula:
`[karat] [metal color] [metal type] [stone/carat/cut if applicable] [product type] [view context]`

**Examples:**
- `ring-front.jpg` → `alt="14K white gold round brilliant diamond solitaire engagement ring, front view"`
- `bracelet-worn.jpg` → `alt="Sterling silver blue sapphire tennis bracelet worn on wrist, lifestyle photo"`
- `necklace-detail.jpg` → `alt="18K rose gold heart pendant, close-up showing diamond pave detail"`
- `earrings-box.jpg` → `alt="Pearl drop earrings in luxury jewelry gift box, holiday packaging"`

### 2. Image Sitemap Entry Template

```xml
<url>
  <loc>https://example.com/products/diamond-ring</loc>
  <image:image>
    <image:loc>https://cdn.example.com/14k-white-gold-diamond-solitaire-ring-front.jpg</image:loc>
    <image:title>14K White Gold Round Diamond Solitaire Engagement Ring</image:title>
    <image:caption>1.0ct round brilliant diamond set in 14K white gold four-prong solitaire setting</image:caption>
  </image:image>
  <image:image>
    <image:loc>https://cdn.example.com/14k-white-gold-diamond-solitaire-ring-side.jpg</image:loc>
    <image:title>Diamond Solitaire Ring Side Profile</image:title>
    <image:caption>Side view showing slim band profile and prong setting height</image:caption>
  </image:image>
  <image:image>
    <image:loc>https://cdn.example.com/14k-white-gold-diamond-solitaire-ring-worn.jpg</image:loc>
    <image:title>Diamond Engagement Ring Worn on Hand</image:title>
    <image:caption>14K white gold diamond solitaire engagement ring styled on hand</image:caption>
  </image:image>
</url>
```

### 3. Shopify Liquid Fix — Responsive Images with WebP

```liquid
{% for image in product.images %}
  <picture>
    <source
      srcset="{{ image | image_url: width: 400, format: 'webp' }} 400w,
              {{ image | image_url: width: 800, format: 'webp' }} 800w,
              {{ image | image_url: width: 1200, format: 'webp' }} 1200w"
      type="image/webp"
      sizes="(max-width: 400px) 400px, (max-width: 800px) 800px, 1200px">
    <img
      src="{{ image | image_url: width: 800 }}"
      srcset="{{ image | image_url: width: 400 }} 400w,
              {{ image | image_url: width: 800 }} 800w,
              {{ image | image_url: width: 1200 }} 1200w"
      sizes="(max-width: 400px) 400px, (max-width: 800px) 800px, 1200px"
      alt="{{ image.alt | escape }}"
      width="{{ image.width }}"
      height="{{ image.height }}"
      {% if forloop.first %}loading="eager" fetchpriority="high"
      {% else %}loading="lazy"{% endif %}>
  </picture>
{% endfor %}
```

---

## SCORING

| Category | Weight |
|---|---|
| Alt text quality | 25% |
| File names | 15% |
| Image count & variety | 20% |
| Format & compression | 20% |
| Dimensions & responsive images | 15% |
| Image sitemap | 5% |

---

*JewelSEO v1.1.0 — jewelseo-images sub-skill*
