# WooCommerce SEO Checklist for Jewelry Stores

**Used by:** jewelseo-platform (when WooCommerce detected)
**Purpose:** WooCommerce-specific SEO checklist for jewelry stores

---

## WordPress/WooCommerce Setup

- [ ] WordPress version up to date (security + SEO features)
- [ ] WooCommerce version up to date
- [ ] SEO plugin installed and configured: Yoast SEO or Rank Math (choose one)
- [ ] SSL configured (Let's Encrypt or paid cert)
- [ ] Quality managed WordPress hosting (Kinsta, WP Engine, Cloudways)
- [ ] CDN enabled (Cloudflare, or host-provided)
- [ ] Image optimization plugin (ShortPixel, Imagify, or Smush)
- [ ] Caching plugin configured (WP Rocket, W3 Total Cache)

## URL Structure

- [ ] Pretty permalinks enabled: Settings > Permalinks > Post name
- [ ] Product base URL clean: `/shop/product-name` or `/products/product-name`
- [ ] Category base URL: `/jewelry/` or `/collections/`
- [ ] No default `/product-category/` in URLs (change in Yoast/settings)

## Duplicate Content Prevention

- [ ] Product tags archive pages: noindex (low value, high duplication)
- [ ] Product attribute pages: assessed, noindex if thin
- [ ] Author archive pages: noindex (for single-author sites)
- [ ] Date archive pages: noindex
- [ ] Duplicate product URLs from WooCommerce filtered variants: canonical set

## Product Pages

- [ ] Yoast/RankMath product title template: `%%title%% - %%sitename%%`
- [ ] Product meta descriptions written for all products
- [ ] WooCommerce product schema enabled (in Yoast or Rank Math)
- [ ] Product categories set up logically (matching jewelseo-shopify category structure)
- [ ] Product tags used sparingly (not for every attribute)
- [ ] Product descriptions unique (not supplier copy)
- [ ] Gallery images all have alt text

## Product Schema (WooCommerce + Yoast)

Yoast premium or Rank Math includes Product schema automatically.
Verify it includes:
- [ ] name, description, image
- [ ] offers (price, currency, availability)
- [ ] aggregateRating (if using reviews plugin)
- [ ] brand
- [ ] sku

For jewelry-specific properties, may need custom code or schema plugin:
- [ ] material (metal type and karat)
- [ ] color (metal color)
- [ ] additionalProperty (stone specs, dimensions)

## Category Pages

- [ ] Category descriptions written (150+ words each)
- [ ] Category images uploaded
- [ ] Category meta titles and descriptions set in Yoast/RankMath
- [ ] Category pages indexed (not accidentally noindex)
- [ ] Subcategory hierarchy logical (e.g., Rings > Engagement Rings > Solitaire)

## Performance Optimization

- [ ] Mobile PageSpeed > 70 (WordPress tends to be slower — critical to optimize)
- [ ] TTFB under 800ms (requires quality hosting + server-side caching)
- [ ] Image compression enabled site-wide
- [ ] CSS/JS minified and combined where possible
- [ ] Font loading optimized (font-display: swap)
- [ ] WooCommerce product images standardized size

## Technical SEO

- [ ] XML sitemap generated (Yoast/RankMath/Jetpack) and submitted to GSC
- [ ] robots.txt configured to block: /wp-admin/, /cart/, /my-account/, /checkout/
- [ ] 301 redirects in place for any URL changes (use Redirection plugin)
- [ ] Broken links audited (use Broken Link Checker plugin)
- [ ] Google Search Console showing no critical errors

---

*JewelSEO v1.1.0 — reference file*
