# JewelSEO — Sitemap Analysis & Generation

**Sub-Skill:** jewelseo-sitemap
**Trigger:** `/jewelseo sitemap <url>`
**Output:** Sitemap audit report + generated sitemap XML + image sitemap

---

## OVERVIEW

An accurate, comprehensive XML sitemap helps Google discover and prioritize crawling of all jewelry product pages, collection pages, and educational content. For large jewelry catalogs (hundreds of products), proper sitemap structure is critical for crawl budget efficiency.

---

## SITEMAP CHECKS

### Section 1 — Sitemap Existence & Accessibility

**Check S1 — XML Sitemap Present**
- Check these locations: `/sitemap.xml`, `/sitemap_index.xml`, `/sitemap1.xml`
- Also check robots.txt for `Sitemap:` directive
- PASS: Sitemap found at standard location
- FAIL: No sitemap found

**Check S2 — Sitemap Accessible**
- PASS: Sitemap returns HTTP 200 with `Content-Type: application/xml` or `text/xml`
- FAIL: 404, 500, redirect, or wrong content type

**Check S3 — Valid XML**
- PASS: Sitemap parses as valid XML (no syntax errors)
- FAIL: XML parse errors

**Check S4 — Sitemap in robots.txt**
- PASS: `Sitemap: https://domain.com/sitemap.xml` present in robots.txt
- WARNING: Sitemap exists but not referenced in robots.txt

**Check S5 — Sitemap Submitted to Google Search Console**
- Cannot verify externally — remind user to verify in GSC

### Section 2 — Sitemap Content Quality

**Check C1 — Products in Sitemap**
- PASS: All product pages included
- FAIL: Products missing from sitemap (Google may not discover them)

**Check C2 — Collections/Categories in Sitemap**
- PASS: All collection/category pages included
- FAIL: Collection pages missing

**Check C3 — Blog/Article Pages**
- PASS: All blog posts included
- WARNING: Blog exists but posts not in sitemap

**Check C4 — Service Pages**
- PASS: Custom design, repair, appraisal pages included
- FAIL: Service pages missing

**Check C5 — Key Static Pages**
- PASS: About, Contact, FAQ, Policies pages in sitemap
- FAIL: Important static pages missing

**Check C6 — noindex Pages in Sitemap**
- FAIL: Any page with `noindex` appearing in sitemap (contradictory to Google)
- Check: `/account`, `/cart`, `/checkout`, search result pages

**Check C7 — Redirect Pages in Sitemap**
- FAIL: 301/302 redirect URLs in sitemap (should only include final destination URLs)

**Check C8 — 404 Pages in Sitemap**
- FAIL: 404 error pages in sitemap (broken links in sitemap)

**Check C9 — Last Modified Dates**
- PASS: `<lastmod>` dates present and accurate (within 30 days of actual last modification)
- WARNING: lastmod dates present but all identical (likely auto-generated, not accurate)
- WARNING: lastmod dates absent (minor issue, Google ignores inaccurate dates)

**Check C10 — Sitemap Size**
- PASS: Under 50,000 URLs and under 50MB per sitemap file
- FAIL: Over limits — requires sitemap index with multiple sitemap files

### Section 3 — Image Sitemap

**Check I1 — Image Sitemap Exists**
- Check for: `/image-sitemap.xml` or `<image:image>` extensions in product sitemap
- PASS: Image sitemap with all product images
- WARNING: No image sitemap (Google may not discover all jewelry images)
- NOTE: Shopify does NOT auto-generate image sitemaps — must create custom

**Check I2 — Image Sitemap Coverage**
- PASS: All product page images in image sitemap with titles and captions
- WARNING: Only some images covered

**Check I3 — Image URLs in Sitemap**
- PASS: Image URLs return 200 and are accessible
- FAIL: Broken image URLs in sitemap

### Section 4 — Priority & Change Frequency

**Check P1 — Priority Values**
- PASS: Priority values assigned logically (homepage 1.0, products 0.8, blog 0.6, utility pages 0.4)
- WARNING: All pages at same priority (0.5 default — no prioritization signal)
- NOTE: Google officially ignores priority tags, but it's still good practice

**Check P2 — Change Frequency**
- PASS: changefreq set appropriately:
  - Products: `monthly` or `weekly` (prices change, stock changes)
  - Blog posts: `yearly` (evergreen content)
  - Homepage: `weekly`
- WARNING: All pages set to `daily` (ignored by Google as gaming attempt)

---

## SITEMAP GENERATION

### Standard Jewelry Store Sitemap Structure

```xml
<?xml version="1.0" encoding="UTF-8"?>
<sitemapindex xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
  <sitemap>
    <loc>https://example.com/sitemap-products.xml</loc>
    <lastmod>2026-01-15</lastmod>
  </sitemap>
  <sitemap>
    <loc>https://example.com/sitemap-collections.xml</loc>
    <lastmod>2026-01-15</lastmod>
  </sitemap>
  <sitemap>
    <loc>https://example.com/sitemap-pages.xml</loc>
    <lastmod>2026-01-15</lastmod>
  </sitemap>
  <sitemap>
    <loc>https://example.com/sitemap-blog.xml</loc>
    <lastmod>2026-01-15</lastmod>
  </sitemap>
  <sitemap>
    <loc>https://example.com/sitemap-images.xml</loc>
    <lastmod>2026-01-15</lastmod>
  </sitemap>
</sitemapindex>
```

### Product Sitemap Template

```xml
<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9"
        xmlns:image="http://www.google.com/schemas/sitemap-image/1.1">
  <url>
    <loc>https://example.com/products/14k-gold-diamond-ring</loc>
    <lastmod>2026-01-10</lastmod>
    <changefreq>monthly</changefreq>
    <priority>0.8</priority>
    <image:image>
      <image:loc>https://example.com/cdn/shop/products/ring-front.jpg</image:loc>
      <image:title>14K White Gold Diamond Solitaire Ring - Front View</image:title>
      <image:caption>1ct round brilliant diamond in 14K white gold four-prong solitaire setting</image:caption>
    </image:image>
    <image:image>
      <image:loc>https://example.com/cdn/shop/products/ring-side.jpg</image:loc>
      <image:title>14K White Gold Diamond Ring - Side Profile</image:title>
      <image:caption>Side view showing slim band profile and prong height</image:caption>
    </image:image>
    <image:image>
      <image:loc>https://example.com/cdn/shop/products/ring-worn.jpg</image:loc>
      <image:title>Diamond Engagement Ring Worn on Hand</image:title>
      <image:caption>14K white gold diamond solitaire ring styled on hand</image:caption>
    </image:image>
  </url>
</urlset>
```

### Shopify Liquid: Auto-Generate Image Sitemap

```liquid
<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9"
        xmlns:image="http://www.google.com/schemas/sitemap-image/1.1">
  {% for product in collections.all.products %}
  <url>
    <loc>{{ shop.url }}/products/{{ product.handle }}</loc>
    <lastmod>{{ product.updated_at | date: "%Y-%m-%d" }}</lastmod>
    <changefreq>monthly</changefreq>
    <priority>0.8</priority>
    {% for image in product.images %}
    <image:image>
      <image:loc>{{ image | image_url: width: 1200 }}</image:loc>
      <image:title>{{ image.alt | default: product.title | xml_escape }}</image:title>
      <image:caption>{{ product.description | strip_html | truncate: 200 | xml_escape }}</image:caption>
    </image:image>
    {% endfor %}
  </url>
  {% endfor %}
</urlset>
```

### Collection Sitemap Template

```xml
<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
  <url>
    <loc>https://example.com/collections/engagement-rings</loc>
    <lastmod>2026-01-15</lastmod>
    <changefreq>weekly</changefreq>
    <priority>0.9</priority>
  </url>
  <url>
    <loc>https://example.com/collections/diamond-rings</loc>
    <lastmod>2026-01-15</lastmod>
    <changefreq>weekly</changefreq>
    <priority>0.9</priority>
  </url>
  <url>
    <loc>https://example.com/collections/wedding-bands</loc>
    <lastmod>2026-01-15</lastmod>
    <changefreq>weekly</changefreq>
    <priority>0.8</priority>
  </url>
</urlset>
```

---

## SCORING

| Category | Weight |
|---|---|
| Sitemap existence & validity | 30% |
| Content completeness | 40% |
| Image sitemap | 20% |
| Last modified accuracy | 10% |

---

*JewelSEO v1.1.0 — jewelseo-sitemap sub-skill*
