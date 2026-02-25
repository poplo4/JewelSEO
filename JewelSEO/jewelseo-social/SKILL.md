# JewelSEO — Social Media SEO Integration

**Sub-Skill:** jewelseo-social
**Trigger:** `/jewelseo social <url>`
**Output:** Social SEO audit + OG tag generation + Pinterest strategy + video SEO strategy

---

## OVERVIEW

Social media and SEO intersect in multiple ways for jewelry businesses: Open Graph tags drive branded search traffic from social shares, Pinterest Rich Pins create direct product discovery, Instagram Shopping enables social commerce, and YouTube product videos rank in Google SERP. This sub-skill audits all social SEO touchpoints.

---

## CHECKS

### Section 1 — Open Graph (OG) Tags

**Check OG1 — og:title**
- PASS: `og:title` set uniquely per page type
  - Homepage: "[Store Name] — Fine Jewelry in [City]"
  - Product: "[Product Name] — [Store Name]"
  - Blog: "[Article Title] — [Store Name]"
- FAIL: Missing or using default template for all pages

**Check OG2 — og:description**
- PASS: 120–160 character compelling description per page
- FAIL: Missing og:description (uses meta description as fallback — often sub-optimal)

**Check OG3 — og:image**
- PASS: High-quality image 1200×630px minimum, under 1MB
- PASS: For products: main product photo
- PASS: For blog: relevant jewelry lifestyle image
- FAIL: No og:image (social shares show broken placeholder)
- FAIL: Small image under 600px wide

**Check OG4 — og:type**
- PASS: `product` for product pages, `article` for blog posts, `website` for homepage
- FAIL: All pages set to `website` regardless of type

**Check OG5 — og:url**
- PASS: Canonical URL set as og:url
- FAIL: Missing or non-canonical URL

**Check OG6 — og:site_name**
- PASS: Store name set in og:site_name
- FAIL: Missing

### Section 2 — Twitter/X Cards

**Check TW1 — twitter:card**
- PASS: `summary_large_image` for product and blog pages (shows large image preview)
- WARNING: `summary` only (small image, less engaging)
- FAIL: No Twitter card meta tags

**Check TW2 — twitter:title and twitter:description**
- PASS: Set uniquely (can differ from OG for optimization)
- FAIL: Missing (falls back to OG tags — acceptable but not ideal)

**Check TW3 — twitter:image**
- PASS: High-quality image set (different from OG can be vertical 2:1 ratio)
- FAIL: Missing

### Section 3 — Pinterest

**Check PIN1 — Pinterest Rich Pins Enabled**
Pinterest Rich Pins automatically sync product price, availability, and description.
- PASS: og:type="product" AND og:price:amount AND og:price:currency set → Rich Pins auto-enabled
- FAIL: Not configured (static pins — price/availability not updated automatically)

**Check PIN2 — Pinterest-Optimized Images on Site**
- PASS: Vertical images (2:3 ratio, minimum 800×1200px) with text overlay available
- FAIL: Only square/horizontal images (perform poorly on Pinterest)

**Check PIN3 — Pinterest Profile Linked**
- PASS: Pinterest profile linked from website footer/social icons
- PASS: Pinterest profile links back to website
- FAIL: No Pinterest connection (missed opportunity — jewelry is top Pinterest category)

**Check PIN4 — Pinterest Boards Quality**
If Pinterest profile found:
- PASS: Boards organized by: product type, occasion, metal/style, seasonal
- WARNING: Single board with all products mixed
- FAIL: No Pinterest presence for a jewelry store (major missed channel)

**Check PIN5 — Pinterest Shopping**
- PASS: Pinterest Catalog connected to product feed
- WARNING: Pinterest profile exists but Shopping Catalog not configured

### Section 4 — Instagram

**Check IG1 — Instagram Profile Linked**
- PASS: Instagram linked from website and links back to website
- FAIL: No Instagram presence (critical for jewelry — extremely visual platform)

**Check IG2 — Instagram Shopping**
- PASS: Instagram Shopping configured with product catalog
- WARNING: Instagram active but Shopping not set up
- FAIL: No Instagram (significant missed channel for jewelry)

**Check IG3 — UGC Integration on Website**
- PASS: Instagram feed or customer tagged photos displayed on homepage/product pages
- WARNING: No UGC integration (missed trust signal)

### Section 5 — YouTube / Video SEO

**Check YT1 — YouTube Channel Exists**
- PASS: YouTube channel with jewelry content (product showcases, craftsmanship, tutorials)
- WARNING: No YouTube presence (video SEO opportunity for jewelry)

**Check YT2 — Video Embedded on Product Pages**
- PASS: Product or category videos embedded on relevant pages
- WARNING: YouTube channel exists but videos not embedded on website

**Check YT3 — VideoObject Schema**
- PASS: VideoObject schema on pages with embedded video
- FAIL: Videos embedded without schema

**Check YT4 — Video Titles Optimized**
If YouTube found:
- PASS: Video titles include keywords: "14K Gold Diamond Ring Review — [Store Name]"
- FAIL: Generic titles: "Video 3", "New Ring"

**Check YT5 — Video Descriptions**
- PASS: Descriptions include: product URL, channel description, relevant keywords, timestamps
- FAIL: Empty or minimal descriptions

### Section 6 — TikTok

**Check TK1 — TikTok Shop Integration**
- PASS: TikTok Shop configured with product catalog (growing channel for jewelry 2024–2026)
- WARNING: TikTok presence but no Shop integration
- INFO: Not expected for all jewelry stores — flag as opportunity

### Section 7 — Facebook

**Check FB1 — Facebook Business Page Linked**
- PASS: Facebook Business Page linked from website
- PASS: Facebook profile links to website (backlink signal)
- FAIL: No Facebook Business Page for physical store

**Check FB2 — Facebook Shop**
- PASS: Facebook Shop configured for e-commerce stores
- WARNING: Not configured

### Section 8 — Schema for Social

**Check SC1 — WebSite Schema with SearchAction**
Enables sitelinks search box in Google:
- PASS: WebSite schema present on homepage:
```json
{
  "@type": "WebSite",
  "url": "https://example.com",
  "potentialAction": {
    "@type": "SearchAction",
    "target": "https://example.com/search?q={search_term_string}",
    "query-input": "required name=search_term_string"
  }
}
```
- FAIL: No WebSite schema

**Check SC2 — SameAs Properties**
- PASS: SameAs in Organization/LocalBusiness schema contains all social profile URLs
- FAIL: SameAs missing or incomplete

---

## GENERATED OUTPUT

### Generated OG Tags — All Page Types

**Homepage:**
```html
<meta property="og:type" content="website">
<meta property="og:title" content="[Store Name] — Fine Jewelry in [City], [Province]">
<meta property="og:description" content="[Store Name] crafts exceptional fine jewelry, custom engagement rings, and wedding bands in [City]. Visit our showroom or shop online. GIA certified gemologists on staff.">
<meta property="og:image" content="https://example.com/images/og-homepage.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:url" content="https://example.com/">
<meta property="og:site_name" content="[Store Name]">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="[Store Name] — Fine Jewelry in [City]">
<meta name="twitter:description" content="[Store Name] crafts exceptional fine jewelry, custom engagement rings, and wedding bands in [City].">
<meta name="twitter:image" content="https://example.com/images/og-homepage.jpg">
```

**Product Page:**
```html
<meta property="og:type" content="product">
<meta property="og:title" content="[Product Name] | [Store Name]">
<meta property="og:description" content="[First 155 chars of product description]">
<meta property="og:image" content="[Main product image URL]">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="1200">
<meta property="og:url" content="[Product canonical URL]">
<meta property="og:site_name" content="[Store Name]">
<meta property="product:price:amount" content="[Price]">
<meta property="product:price:currency" content="CAD">
<meta property="product:availability" content="in stock">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="[Product Name] | [Store Name]">
<meta name="twitter:image" content="[Main product image URL]">
```

### Pinterest Strategy for Jewelry Stores

```markdown
## Pinterest Strategy — [Store Name]

### Board Structure Recommended:

1. **Engagement Rings** — All engagement ring styles
2. **Wedding Bands** — His, hers, stackable, matching sets
3. **Diamond Jewelry** — All diamond pieces
4. **Custom Jewelry Design** — Before/after, CAD renders, finished pieces
5. **[City] Jeweler** — Store photos, workshop, team, local events
6. **Valentine's Day Jewelry** — Seasonal (activate Jan–Feb)
7. **Mother's Day Gifts** — Seasonal (activate April–May)
8. **Ring Inspiration** — Curated mood board including third-party content
9. **Jewelry Care Tips** — Educational infographics
10. **[Metal] Jewelry** — e.g., "Rose Gold Jewelry", "Sterling Silver"

### Pin Image Requirements:
- Ratio: 2:3 (800×1200px or 1000×1500px)
- Include product name + price as text overlay on promotional pins
- Use warm, lifestyle-style photography (not clinical white background)
- Add store URL watermark at bottom

### Pinterest SEO:
- Board descriptions: 200+ words with keywords
- Pin descriptions: 100+ words per pin
- Use hashtags: #JewelryDesign #EngagementRing #[City]Jeweler
- Link every pin to corresponding product/page on website
```

### Video SEO Strategy

```markdown
## YouTube/Video SEO for Jewelry

### Video Types That Rank Well:
1. "How to choose an engagement ring" — Educational, high search volume
2. "[Product name] review" — Transactional intent
3. "Custom jewelry design process" — E-E-A-T + trust building
4. "Diamond 4Cs explained" — Educational, evergreen
5. "Lab vs natural diamond comparison" — High-traffic topic
6. "Jewelry repair — [specific service] explained"
7. "[Store Name] store tour" — Brand/local trust

### YouTube SEO Formula:
- Title: "[Primary Keyword] — [Store Name] | [Year]"
- Description: First 2 sentences contain primary keyword + store URL
- Tags: 15–20 tags including brand, location, product type, occasion
- Chapters: Timestamped table of contents for videos over 3 minutes
- End screens: Link to website and related video
- Cards: Link to relevant products/pages at mention point

### VideoObject Schema:
```json
{
  "@context": "https://schema.org",
  "@type": "VideoObject",
  "name": "[Video Title]",
  "description": "[Video Description]",
  "thumbnailUrl": "[Thumbnail URL]",
  "uploadDate": "[Upload Date ISO 8601]",
  "duration": "PT[X]M[X]S",
  "contentUrl": "[Video URL]",
  "embedUrl": "[Embed URL]",
  "publisher": {
    "@type": "Organization",
    "name": "[Store Name]",
    "logo": "[Logo URL]"
  }
}
```
```

---

## SCORING

| Category | Weight |
|---|---|
| Open Graph tags | 30% |
| Pinterest optimization | 25% |
| Instagram/social presence | 20% |
| Video SEO | 15% |
| Schema for social | 10% |

---

*JewelSEO v1.1.0 — jewelseo-social sub-skill*
