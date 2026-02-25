# JewelSEO Shopify Guide

> Everything Shopify jewelry stores need to know about SEO — issues, fixes, and code.

---

## Why Shopify Jewelry Stores Have Unique SEO Challenges

Shopify is the most popular e-commerce platform for jewelry stores. But it has several built-in behaviors that create SEO problems if left unaddressed:

1. **Dual URL structure** — Products can be accessed at two different URLs
2. **Filter/faceted navigation** — Creates thousands of low-value URLs
3. **Duplicate pagination** — Old `?page=` parameters still indexed
4. **Image optimization limitations** — Manual work needed for WebP and srcset
5. **Collection descriptions** — Blank by default, missing SEO value
6. **App bloat** — Third-party apps silently slow your store

---

## Problem 1: Dual URL Duplicate Content

### The Problem

Every Shopify product exists at two valid URLs:

```
https://yourstore.com/products/diamond-engagement-ring
https://yourstore.com/collections/engagement-rings/products/diamond-engagement-ring
```

Both URLs return a 200 OK response. Both can be indexed. This splits your link equity and confuses Google about which URL to rank.

### How to Detect It

Run:
```
/jewelseo shopify https://yourstore.com
```

Or check manually: visit both URLs — if both load your product page, you have this issue.

### The Fix

Add a canonical tag in your theme that always points to the `/products/` URL:

**In `snippets/seo.liquid` (create if doesn't exist):**
```liquid
{% if template contains 'product' %}
  <link rel="canonical" href="{{ product.url | prepend: shop.url }}">
{% elsif template contains 'collection' %}
  <link rel="canonical" href="{{ collection.url | prepend: shop.url }}">
{% elsif template contains 'article' %}
  <link rel="canonical" href="{{ article.url | prepend: shop.url }}">
{% else %}
  <link rel="canonical" href="{{ canonical_url }}">
{% endif %}
```

**In your `theme.liquid` `<head>` section:**
```liquid
{% render 'seo' %}
```

---

## Problem 2: Filter URLs Creating Duplicate Content

### The Problem

Shopify's collection filters create unique URLs for every combination:

```
/collections/rings?filter.p.m.jewelry.metal=gold
/collections/rings?filter.p.m.jewelry.metal=silver
/collections/rings?sort_by=price-ascending&filter.p.m.jewelry.metal=gold
```

With 5 metal types × 5 stone types × 3 sort options = 75+ low-value URLs from one collection.

### The Fix

Add filter URL canonicalization to your collection template:

```liquid
{% comment %} In your collection template {% endcomment %}
{% if current_tags or sort_by %}
  <link rel="canonical" href="{{ collection.url | prepend: shop.url }}">
{% else %}
  <link rel="canonical" href="{{ canonical_url }}">
{% endif %}
```

Also add to `robots.txt.liquid` (Shopify 2.0 themes):

```
Disallow: /collections/*?*
Allow: /collections/
```

---

## Problem 3: Missing Collection Descriptions

### The Problem

Shopify collection pages are blank by default. Collections for "engagement rings," "diamond necklaces," etc. have no text content — just product grids. Google has nothing to evaluate for E-E-A-T.

### The Fix

**Add descriptions to every major collection.** Target 150–300 words per collection.

Template for collection descriptions:

```
[Collection Name] — [Brand Name]

[Opening: Define the collection and who it's for]
Explore our [collection name] collection, featuring [brief description of what's in it].
[One sentence about your craftsmanship/quality standards]

[Middle: Educational/helpful content]
[Metal/material information relevant to this collection]
[Style or occasion information]
[What makes your collection different]

[Closing: Call to action + trust signal]
All [collection type] are [quality statement]. Browse our selection or [contact us / book a consultation] for personalized recommendations.
[Optional: GIA certification mention, warranty, or Canadian-specific trust signal]
```

**Example (Engagement Rings collection):**

```
Engagement Rings — Rochdi Jewellers Edmonton

Find the ring that tells your story. Our engagement ring collection features hand-selected diamonds and custom settings crafted by GIA-certified bench jewellers in our Edmonton workshop.

Every diamond we carry meets our strict quality standards — we stock only certified stones (GIA, AGS, or IGI) with cut grades of Very Good or better. Our settings range from classic solitaires to intricate pavé and halo designs in 14K and 18K gold, platinum, and palladium.

Shopping for an engagement ring is one of the most meaningful purchases you'll make. We offer complimentary consultations, conflict-free diamond sourcing, and the ability to design a completely custom ring if you don't see exactly what you're looking for.

All engagement rings include a lifetime warranty, complimentary resizing for the first year, and free cleaning for life. Visit us in Edmonton or shop online with free insured shipping across Canada.
```

---

## Problem 4: Image Optimization

### Why Jewelry Images Are Different

Jewelry stores need:
- **1000×1000px minimum** for zoom functionality
- **Multiple angles** (front, side, detail, lifestyle)
- **Clean white background** for product images
- **Fast loading** for Core Web Vitals (LCP)

These requirements conflict: high-resolution images + fast loading = careful optimization.

### Shopify's Image CDN

Shopify's CDN does a lot automatically, but you need to implement `srcset` correctly for WebP delivery.

**In your product image snippet:**
```liquid
{% assign image = product.featured_image %}
<img
  src="{{ image | image_url: width: 800 }}"
  srcset="{{ image | image_url: width: 400 }} 400w,
          {{ image | image_url: width: 800 }} 800w,
          {{ image | image_url: width: 1200 }} 1200w,
          {{ image | image_url: width: 1600 }} 1600w"
  sizes="(min-width: 1200px) 600px,
         (min-width: 750px) 50vw,
         100vw"
  alt="{{ image.alt | escape }}"
  width="{{ image.width }}"
  height="{{ image.height }}"
  loading="{% if forloop.first %}eager{% else %}lazy{% endif %}"
  {% if forloop.first %}fetchpriority="high"{% endif %}
>
```

Shopify's CDN automatically serves WebP when the browser supports it — you just need to use the `image_url` filter (not the old `img_url` filter, which is deprecated).

### Preloading the Hero Image

The product hero image is almost always the LCP element. Preload it:

```liquid
{% if template contains 'product' %}
  {% assign hero = product.featured_image %}
  <link rel="preload" as="image"
    href="{{ hero | image_url: width: 800 }}"
    imagesrcset="{{ hero | image_url: width: 400 }} 400w,
                 {{ hero | image_url: width: 800 }} 800w,
                 {{ hero | image_url: width: 1200 }} 1200w"
    imagesizes="(min-width: 750px) 50vw, 100vw">
{% endif %}
```

---

## Problem 5: Missing or Incomplete Schema

### Shopify Dawn Theme Schema

The Dawn theme (Shopify's default) includes basic Product schema but misses jewelry-specific properties. You need to enhance it.

**Full jewelry Product schema (add to `snippets/product-schema.liquid`):**

```liquid
<script type="application/ld+json">
{
  "@context": "https://schema.org/",
  "@type": "Product",
  "name": {{ product.title | json }},
  "url": {{ request.origin | append: product.url | json }},
  "image": [
    {% for image in product.images %}
      {{ image | image_url: width: 1200 | prepend: 'https:' | json }}{% unless forloop.last %},{% endunless %}
    {% endfor %}
  ],
  "description": {{ product.description | strip_html | json }},
  "sku": {{ product.selected_or_first_available_variant.sku | json }},
  "brand": {
    "@type": "Brand",
    "name": {{ shop.name | json }}
  },
  "offers": {
    "@type": "Offer",
    "url": {{ request.origin | append: product.url | json }},
    "priceCurrency": "CAD",
    "price": {{ product.price | money_without_currency | remove: ',' }},
    "availability": "{% if product.available %}https://schema.org/InStock{% else %}https://schema.org/OutOfStock{% endif %}",
    "itemCondition": "https://schema.org/NewCondition",
    "seller": {
      "@type": "Organization",
      "name": {{ shop.name | json }}
    }
  }
  {% for tag in product.tags %}
    {% if tag contains 'karat:' %}
      ,"material": {{ tag | remove: 'karat:' | strip | json }}
    {% endif %}
  {% endfor %}
}
</script>
```

*Tip: Use Shopify product tags with prefixes (e.g., `karat:14K`, `stone:diamond`, `cut:round`) to populate schema dynamically.*

---

## Problem 6: App Bloat Slowing Your Store

Every app you install adds JavaScript. Common culprits:

| App Type | Typical Impact | Action |
|---|---|---|
| Pop-up/email capture | +200-500ms | Delay load by 3s or remove |
| Chat widgets | +300-800ms | Load on interaction only |
| Review apps | +100-400ms | Lazy load below the fold |
| Loyalty programs | +200-600ms | Evaluate ROI vs speed cost |
| Currency converters | +100-300ms | Use Shopify Markets instead |
| Product recommendation | +200-500ms | Lazy load |

**To audit your app scripts:**
1. Open Chrome DevTools → Network tab
2. Filter by JS
3. Reload your product page
4. Sort by size — third-party scripts are usually the largest

Run `/jewelseo technical https://yourstore.com` for a full breakdown.

---

## Shopify-Specific SEO Checklist

### Store Setup
- [ ] Custom domain connected (not yourstore.myshopify.com)
- [ ] SSL certificate active (padlock in browser)
- [ ] Google Search Console connected
- [ ] Google Analytics 4 installed
- [ ] Google Merchant Center connected

### URL Structure
- [ ] All product URLs are clean (`/products/14k-gold-ring` not `/products/14k-gold-ring-12345`)
- [ ] Collection URLs are descriptive (`/collections/engagement-rings`)
- [ ] No `?variant=` in canonical URLs

### Duplicate Content
- [ ] Canonical tags in theme.liquid
- [ ] Filter URLs excluded from robots.txt
- [ ] Pagination handled (no `?page=` indexed)

### Collections
- [ ] All major collections have 150+ word descriptions
- [ ] Collection meta titles include primary keywords
- [ ] Collection meta descriptions are unique and compelling

### Products
- [ ] Every product has unique title (not just model number)
- [ ] Every product has unique description (not supplier copy)
- [ ] Every product has alt text on all images
- [ ] Key products have schema markup

### Performance
- [ ] Hero product image has `fetchpriority="high"`
- [ ] Off-screen images use `loading="lazy"`
- [ ] WebP images served via Shopify CDN
- [ ] Unnecessary apps removed or delayed

### Sitemap
- [ ] `/sitemap.xml` accessible
- [ ] Sitemap submitted to Search Console
- [ ] Out-of-stock products excluded (optional but recommended)

---

## Canadian Shopify Stores

Additional requirements:
- [ ] Currency set to CAD as primary
- [ ] Shipping rates include Canadian provinces
- [ ] Privacy policy includes PIPEDA language
- [ ] Interac/debit payment method visible
- [ ] `.ca` domain used (or `ca` subdirectory)

See [Canadian Jewelry SEO Guide](canadian-jewelry-guide.md) for full details.

---

## Running the Shopify Audit

```
/jewelseo shopify https://yourshopifystore.com
```

This will detect Shopify automatically and run all Shopify-specific checks. Outputs:
- Platform detection confirmation
- Dual URL status
- Collection description audit
- Performance scores
- Schema status
- 5 ready-to-use Liquid code fixes

---

*See also: [Technical SEO Guide](commands-reference.md#jewelseo-technical) | [Canadian Jewelry SEO Guide](canadian-jewelry-guide.md)*
