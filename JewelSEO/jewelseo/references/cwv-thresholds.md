# Core Web Vitals Thresholds Reference

**Used by:** jewelseo-technical
**Purpose:** Current CWV thresholds and jewelry-specific performance benchmarks

---

## Current Thresholds (2024–2026)

| Metric | Good | Needs Improvement | Poor |
|---|---|---|---|
| **LCP** (Largest Contentful Paint) | < 2.5s | 2.5s – 4.0s | > 4.0s |
| **INP** (Interaction to Next Paint) | < 200ms | 200ms – 500ms | > 500ms |
| **CLS** (Cumulative Layout Shift) | < 0.1 | 0.1 – 0.25 | > 0.25 |
| **TTFB** (Time to First Byte) | < 800ms | 800ms – 1.8s | > 1.8s |
| **FCP** (First Contentful Paint) | < 1.8s | 1.8s – 3.0s | > 3.0s |

**Note:** INP replaced FID (First Input Delay) as an official Core Web Vital in March 2024.

---

## Jewelry E-Commerce Benchmarks

### LCP (Largest Contentful Paint)
**Primary culprits for jewelry sites:**
1. Hero banner image (often 2–5MB unoptimized)
2. First product image without preload
3. Render-blocking Google Fonts or custom web fonts
4. Third-party scripts delaying page render

**Target fix:**
```html
<!-- Preload LCP image -->
<link rel="preload" as="image" href="hero.webp" fetchpriority="high">

<!-- First product image — never lazy load -->
<img src="product.webp" loading="eager" fetchpriority="high" alt="...">
```

### INP (Interaction to Next Paint)
**Primary culprits for jewelry sites:**
1. Too many Shopify/WooCommerce apps (each adds JS)
2. Product zoom library (can block main thread)
3. Size/variant selector with complex logic
4. Chat widgets and loyalty app scripts
5. Large React/Vue bundles

**Target fix:**
- Audit and remove unused apps/plugins
- Replace heavy zoom libraries with CSS zoom or lightweight alternatives
- Load third-party scripts with `defer` or load conditionally

### CLS (Cumulative Layout Shift)
**Primary culprits for jewelry sites:**
1. Product images without width/height attributes
2. Late-loading promotional announcement bars
3. Web font loading causing text reflow
4. Dynamically injected content (reviews widget, app content)
5. Pinterest badge or other late-loading widgets

**Target fix:**
```html
<!-- Always specify image dimensions -->
<img src="ring.jpg" width="800" height="800" alt="...">

<!-- Prevent font CLS with font-display -->
@font-face {
  font-family: 'CustomFont';
  font-display: swap; /* or 'optional' for less reflow risk */
}
```

---

## PageSpeed Score Targets

| Device | Minimum | Target | Excellent |
|---|---|---|---|
| Mobile | 50+ | 70+ | 90+ |
| Desktop | 75+ | 90+ | 95+ |

**Industry average for jewelry e-commerce:** Mobile ~45, Desktop ~72
**Top performers:** Mobile 75+, Desktop 92+

---

## Measurement Tools

1. **Google PageSpeed Insights** (pagespeed.web.dev) — Uses real CrUX data + lab data
2. **Google Search Console** — Core Web Vitals report (field data from real users)
3. **Chrome DevTools** — Lighthouse audit for lab data
4. **WebPageTest** (webpagetest.org) — Detailed waterfall analysis
5. **GTmetrix** — Good for identifying specific bottlenecks

---

## TTFB by Hosting Platform

| Platform | Typical TTFB | Notes |
|---|---|---|
| Shopify | 150–400ms | Generally fast; shared infrastructure |
| WooCommerce (shared hosting) | 500ms–2s | Highly variable; quality hosting critical |
| WooCommerce (managed WP hosting) | 200–600ms | Better; Kinsta, WP Engine, Cloudways |
| BigCommerce | 200–500ms | Generally good |
| Custom/VPS | Varies | Depends entirely on server config |

---

*JewelSEO v1.1.0 — reference file*
