# JewelSEO — Shopify-Specific SEO Audit

**Sub-Skill:** jewelseo-shopify
**Trigger:** `/jewelseo shopify <url>` OR auto-loaded when Shopify is detected
**Reference Files:** shopify-seo-checklist.md, shopify-liquid-seo-fixes.md, google-merchant-center-jewelry.md
**Output:** Shopify SEO audit + Liquid code fixes + Google Merchant Center recommendations

---

## OVERVIEW

Shopify has specific SEO quirks affecting jewelry stores significantly: duplicate content from collection/product URL structures, limited control over some meta tags, pagination issues, and theme performance. This sub-skill covers all Shopify-specific checks on top of standard jewelry SEO.

---

## DETECTION

This skill activates when ANY of these signals are detected:
- `cdn.shopify.com` assets in page source
- `Shopify.theme` JavaScript object present
- `X-ShopId` HTTP header present
- `.myshopify.com` referenced in source
- `/collections/` URL pattern
- `shopify_pay` in payment button markup

---

## SHOPIFY SEO CHECKS

### Section 1 — Theme Performance

**Check T1 — PageSpeed Score**
- PASS: Mobile > 70, Desktop > 90
- WARNING: Mobile 50–70, Desktop 70–90
- FAIL: Mobile < 50, Desktop < 70

**Check T2 — LCP (Largest Contentful Paint)**
- PASS: Under 2.5 seconds
- WARNING: 2.5–4.0 seconds
- FAIL: Over 4.0 seconds
- Common jewelry LCP culprit: unoptimized hero banner or first product image loaded without `fetchpriority="high"`

**Check T3 — INP (Interaction to Next Paint)**
- PASS: Under 200ms
- WARNING: 200–500ms
- FAIL: Over 500ms
- Common culprit: too many Shopify apps injecting JavaScript

**Check T4 — CLS (Cumulative Layout Shift)**
- PASS: Under 0.1
- WARNING: 0.1–0.25
- FAIL: Over 0.25
- Common jewelry CLS culprit: images without width/height attributes, late-loading promotional banners

**Check T5 — Render-Blocking Resources**
- PASS: CSS/JS either deferred, async, or inlined for critical path
- FAIL: Multiple render-blocking scripts in `<head>`

**Check T6 — App Bloat**
- FAIL: 10+ Shopify apps installed (estimate from unique script domains)
- WARNING: 6–10 apps
- PASS: Under 6 apps

### Section 2 — URL Structure & Duplicate Content

**Check U1 — Shopify Dual URL Duplicate Content**
Shopify creates two valid URLs for every product:
- `/products/product-handle` (canonical URL)
- `/collections/collection-name/products/product-handle` (collection context)

- PASS: Collection-context product URLs have canonical pointing to `/products/product-handle`
- FAIL: Both URLs indexed without canonical tag

**Verify in theme.liquid:**
```liquid
<link rel="canonical" href="{{ canonical_url }}">
```
Shopify sets `canonical_url` correctly automatically — verify it's in `<head>`.

**Check U2 — Clean Collection URLs**
- PASS: `/collections/diamond-rings` (clean)
- FAIL: `/collections/all?sort_by=price&filter=color:white` indexed (filtered URLs)

**Check U3 — Filter/Sort URL Handling**
- PASS: Filter URLs have canonical to base collection URL OR blocked in robots.txt
- FAIL: Thousands of filtered URLs indexed (index bloat)

```
# Add to robots.txt to block filter URLs:
Disallow: /collections/*sort_by*
Disallow: /collections/*+*
Disallow: /collections/*%2B*
```

**Check U4 — Pagination Handling**
- PASS: Paginated collections handled (infinite scroll with proper canonicals OR rel=prev/next)
- FAIL: Page 2+ of collections indexed without handling

**Check U5 — Search Results Page Indexed**
- PASS: `/search` has `noindex` OR is Disallowed in robots.txt
- FAIL: Search results indexed (thin/duplicate content)

**Check U6 — Tag/Vendor/Type Pages**
- PASS: `/collections/types`, `/collections/vendors`, tag collection pages handled (noindex or disallowed)
- FAIL: These auto-generated pages indexed

**Check U7 — Product Handle Quality**
- PASS: Handles are SEO-friendly: `14k-gold-diamond-solitaire-ring`
- FAIL: Handles contain SKU codes: `sku-jr39281-wg`
- FAIL: Handles over 75 characters

### Section 3 — Meta Fields

**Check M1 — Homepage Title**
- PASS: Custom title set in Shopify Admin › Online Store › Preferences
- FAIL: Default theme title (usually just store name)

**Check M2 — Product SEO Fields**
- PASS: Each product has unique optimized title + 150–160 char meta description in SEO tab
- FAIL: Meta descriptions missing (Shopify auto-generates from description — often poor)

**Check M3 — Collection Meta Fields**
- PASS: All collections have unique title and meta description
- FAIL: Collections using default/empty meta fields

**Check M4 — Blog Post Meta Fields**
- PASS: Blog articles have SEO-optimized titles and meta descriptions
- FAIL: Blog articles using default titles

### Section 4 — Sitemap

**Check S1 — Shopify Auto-Sitemap**
- PASS: `yourdomain.com/sitemap.xml` accessible and valid
- FAIL: Sitemap not accessible

**Check S2 — Image Sitemap**
- WARNING: Shopify's default sitemap does NOT include image sitemaps
- Action: Generate and link custom image sitemap at `/image-sitemap.xml`

**Check S3 — Sitemap Submitted to GSC**
- Remind user to verify submission in Google Search Console

### Section 5 — robots.txt

**Check R1 — robots.txt Accessible**
- PASS: Returns 200 with content
- FAIL: 404 or error

**Check R2 — Critical Pages Not Blocked**
- PASS: `/products/` and `/collections/` crawlable
- FAIL: These paths accidentally blocked

**Check R3 — Admin/Cart Blocked**
- PASS: `/admin`, `/cart`, `/checkout`, `/account`, `/orders` blocked
- FAIL: These paths crawlable

**Recommended Shopify robots.txt for Jewelry:**
```
User-agent: *
Disallow: /admin
Disallow: /cart
Disallow: /orders
Disallow: /checkouts/
Disallow: /checkout
Disallow: /account
Disallow: /collections/*sort_by*
Disallow: /collections/*+*
Disallow: /collections/*%2B*
Disallow: /search
Sitemap: https://yourdomain.com/sitemap.xml
```

### Section 6 — Collection Architecture for Jewelry

**Check C1 — Jewelry Category Hierarchy**
PASS if these collection types exist:
- By product type: rings, necklaces, bracelets, earrings, pendants, brooches
- By material: gold jewelry, silver jewelry, platinum jewelry, rose gold
- By occasion: engagement rings, wedding bands, anniversary, birthday, graduation, Mother's Day
- By stone: diamond, sapphire, emerald, ruby, pearl, moissanite (for main stones stocked)
- By price range (optional but useful for gift shoppers)

FAIL: Only one flat "all products" collection

**Check C2 — Collection Descriptions**
- PASS: Each collection has unique 150+ word keyword-rich description
- WARNING: Short descriptions under 100 words
- FAIL: No collection descriptions (huge missed SEO opportunity)

**Check C3 — Internal Linking Between Collections**
- PASS: Related collections linked within collection descriptions
- FAIL: Collections isolated with no cross-linking

### Section 7 — Google Shopping / Merchant Center

**Check G1 — Product Identifiers**
- PASS: GTIN (UPC/EAN) OR Brand + MPN present for products
- WARNING: Some products missing identifiers
- FAIL: No identifiers (reduces Google Shopping visibility and ad performance)

**Check G2 — Jewelry Category Mapping**
Products should map to Google Shopping categories:
- Rings → Apparel & Accessories > Jewelry > Rings
- Necklaces → Apparel & Accessories > Jewelry > Necklaces
- Earrings → Apparel & Accessories > Jewelry > Earrings
- Bracelets → Apparel & Accessories > Jewelry > Bracelets
- Watches → Apparel & Accessories > Jewelry > Watches

**Check G3 — Required Feed Attributes**
- PASS: id, title, description, link, image_link, availability, price, brand all present
- PASS (jewelry extras): material, color, size present
- FAIL: Missing required or recommended attributes

### Section 8 — Mobile Experience

**Check MO1 — Product Image Zoom on Mobile**
- PASS: Pinch-to-zoom works on product images (critical for jewelry detail)
- FAIL: Zoom disabled on mobile (dealbreaker for jewelry shoppers)

**Check MO2 — Navigation on Mobile**
- PASS: Hamburger menu or mobile nav works correctly
- FAIL: Navigation broken on mobile

**Check MO3 — Product Info Readable**
- PASS: Product specifications readable without horizontal scroll
- FAIL: Tables or spec lists overflow on mobile

### Section 9 — 404 & Redirects

**Check E1 — Custom 404 Page**
- PASS: Custom 404 with helpful navigation and search
- FAIL: Default Shopify 404 (poor user experience)

**Check E2 — Redirect Chains**
- PASS: All redirects go directly from old URL to final URL (A → C)
- FAIL: Redirect chains detected (A → B → C) — dilutes PageRank

**Check E3 — Legacy URLs Redirected**
- PASS: Old product/collection URLs redirect to new ones
- FAIL: Old URLs returning 404 (lost PageRank + bad user experience)

---

## SHOPIFY CODE FIXES

### Fix 1 — Add Collection Descriptions to Theme

In your collection template (`collection.liquid` or `sections/collection-template.liquid`):
```liquid
{% if collection.description != blank %}
  <div class="collection-description rte">
    {{ collection.description }}
  </div>
{% endif %}
```

### Fix 2 — Canonical Tag Verification

In `theme.liquid` `<head>`:
```liquid
<link rel="canonical" href="{{ canonical_url }}">
```

### Fix 3 — Structured Data for Collections

```liquid
<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "CollectionPage",
  "name": "{{ collection.title | escape }}",
  "description": "{{ collection.description | strip_html | truncate: 300 | escape }}",
  "url": "{{ canonical_url }}",
  "numberOfItems": {{ collection.products_count }}
}
</script>
```

### Fix 4 — Pagination Meta Tags

```liquid
{% if paginate.previous %}
  <link rel="prev" href="{{ paginate.previous.url }}">
{% endif %}
{% if paginate.next %}
  <link rel="next" href="{{ paginate.next.url }}">
{% endif %}
```

### Fix 5 — Preload LCP Image (Hero Banner)

```liquid
{% assign hero_image = section.settings.hero_image %}
{% if hero_image %}
  <link rel="preload" as="image"
    href="{{ hero_image | image_url: width: 1200 }}"
    imagesrcset="{{ hero_image | image_url: width: 600 }} 600w,
                 {{ hero_image | image_url: width: 1200 }} 1200w"
    imagesizes="100vw"
    fetchpriority="high">
{% endif %}
```

---

## SCORING

| Category | Weight |
|---|---|
| Core Web Vitals | 25% |
| URL structure & duplicate content | 20% |
| Collection architecture | 15% |
| Meta fields quality | 15% |
| Google Shopping | 10% |
| robots.txt & sitemap | 10% |
| Mobile experience | 5% |

---

*JewelSEO v1.1.0 — jewelseo-shopify sub-skill*
