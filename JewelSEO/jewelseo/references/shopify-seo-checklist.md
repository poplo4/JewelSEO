# Shopify SEO Master Checklist

**Used by:** jewelseo-shopify
**Purpose:** Complete Shopify-specific SEO checklist for jewelry stores

---

## Store Setup
- [ ] Custom domain connected (.ca or .com — no .myshopify.com)
- [ ] SSL enabled (automatic on Shopify)
- [ ] Store name and meta set in Online Store > Preferences
- [ ] Homepage title: "[Store Name] — Fine Jewelry in [City]" (under 60 chars)
- [ ] Homepage meta description: 150–160 chars, location + specialty + CTA
- [ ] Google Analytics 4 connected
- [ ] Google Search Console verified
- [ ] Google Merchant Center connected (if running Shopping ads)
- [ ] Bing Webmaster Tools verified

## URL Structure
- [ ] All product handles are SEO-friendly (no SKU codes)
- [ ] Collection handles are descriptive (/collections/engagement-rings)
- [ ] No URL changes made after indexing without 301 redirects
- [ ] Trailing slash consistent throughout

## Duplicate Content Prevention
- [ ] canonical_url in theme.liquid `<head>`
- [ ] Filter/sort URLs blocked in robots.txt
- [ ] Search results page noindex
- [ ] Account, cart, checkout noindex
- [ ] Tag pages assessed (noindex or canonical to collection)

## Sitemap
- [ ] /sitemap.xml accessible
- [ ] Sitemap submitted to Google Search Console
- [ ] Sitemap submitted to Bing Webmaster Tools
- [ ] Custom image sitemap created (Shopify default doesn't include images)

## Collection Pages
- [ ] Every collection has unique description (150+ words)
- [ ] Collection title in H1
- [ ] Collection description visible above or below product grid
- [ ] Related collections linked within descriptions
- [ ] All collections have unique meta title and description

## Product Pages
- [ ] Every product has unique SEO title
- [ ] Every product has unique meta description
- [ ] Product URL handles are descriptive
- [ ] Product images have descriptive alt text
- [ ] Product images have descriptive file names
- [ ] At least 3 images per product
- [ ] Product descriptions are unique (NOT supplier copy)
- [ ] Product schema JSON-LD in product template

## Blog / Content
- [ ] Blog section active
- [ ] Blog posts have SEO-optimized titles
- [ ] Blog posts have custom meta descriptions
- [ ] Internal links from blog posts to relevant products
- [ ] Author attribution on all blog posts

## Performance
- [ ] Mobile PageSpeed > 70
- [ ] LCP < 2.5s
- [ ] CLS < 0.1
- [ ] INP < 200ms
- [ ] Hero images preloaded with fetchpriority="high"
- [ ] Product images use srcset with multiple sizes
- [ ] WebP images served (Shopify CDN supports this)
- [ ] Unused apps removed

## Apps Audit
- [ ] Every installed app reviewed for necessity
- [ ] Apps that are inactive but still loading scripts removed
- [ ] Verify: each app is earning its performance cost

## Schema
- [ ] Product schema on all product pages
- [ ] JewelryStore schema on homepage/contact page
- [ ] BreadcrumbList on all non-homepage pages
- [ ] FAQPage schema on FAQ/guides
- [ ] AggregateRating in schema (if reviews app present)

## Local (Physical Stores)
- [ ] Contact page with address, phone, hours
- [ ] Google Maps embedded on contact page
- [ ] LocalBusiness schema with JewelryStore type
- [ ] NAP consistent with Google Business Profile

---

*JewelSEO v1.1.0 — reference file*
