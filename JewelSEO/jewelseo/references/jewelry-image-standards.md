# Jewelry Image Standards Reference

**Used by:** jewelseo-images
**Purpose:** Image quality and optimization standards for jewelry e-commerce

---

## Image Type Requirements

### Product-on-White (Primary Image)
- Background: Pure white (#FFFFFF) or off-white (#FAFAFA)
- Product fills 80–90% of frame
- Minimum resolution: 1000×1000px
- Ideal resolution: 2000×2000px (enables quality zoom)
- Format: WebP with JPEG fallback
- File size: Under 200KB (WebP), under 300KB (JPEG)
- Required for: Google Shopping, Product schema, primary catalog display

### Detail/Macro Shot
- Shows: Stone quality, setting detail, hallmark stamps
- Minimum resolution: 1200px on short side
- Depth of field: Shallow (background soft, subject sharp)
- Lighting: Must show brilliance/sparkle in faceted stones
- File size: Under 300KB (jewelry detail requires higher quality)

### Lifestyle/Worn Shot
- Shows: Product worn in natural setting (on hand, on neck, on ear, etc.)
- Minimum resolution: 1200×1600px (portrait orientation ideal)
- Styling: Hands/skin should look natural and appealing (manicured nails, neutral polish)
- Background: Clean but not plain white — natural setting, marble, fabric, nature
- File size: Under 400KB

### 360° View / Video
- If video: minimum 1080p, max 30 seconds
- If 360°: minimum 36 frames
- Must be operable via keyboard (accessibility)
- Autoplay: NEVER autoplay with audio; autoplay muted + pause button is acceptable

### Pinterest-Optimized Images
- Ratio: 2:3 (e.g., 1000×1500px or 800×1200px)
- Text overlay: Product name + price in lower third (for pin)
- Brand watermark: Lower corner (subtle)
- Background: Can be lifestyle or product-on-white
- Bright, high-contrast images perform best on Pinterest

---

## Alt Text Formula

**Structure:** [Karat] [Metal Color] [Metal Type] [Stone(s)] [Product Type] [View Type/Context]

**Rules:**
1. Start with most specific material information
2. Include stone type and key attribute (carat weight if significant)
3. Name product type explicitly
4. Add context if relevant (worn, detail, packaging)
5. No keyword stuffing
6. 10–125 characters

**Good Examples:**
- `alt="14K white gold 1ct round diamond solitaire engagement ring, front view"`
- `alt="Sterling silver pink sapphire halo pendant necklace on model"`
- `alt="18K rose gold diamond eternity band, close-up showing pavé setting"`
- `alt="Handmade platinum 3-stone diamond ring with trillion side stones"`
- `alt="Pearl strand necklace with 14K gold clasp, laid on navy velvet"`

**Bad Examples:**
- `alt="ring"` (too brief)
- `alt="beautiful sparkly ring perfect for engagement diamond 14k gold solitaire white gold"` (keyword stuffing)
- `alt="IMG_4523.jpg"` (filename — never use)
- `alt=""` (wrong — empty alt only for purely decorative images)

---

## File Naming Formula

**Structure:** [karat]-[metal-color]-[stone]-[product-type]-[view].jpg

**Rules:**
1. All lowercase
2. Hyphens only (no spaces, underscores, or special characters)
3. No karat symbol (write out "14k" not "14K")
4. Use common abbreviations sparingly (cz for cubic zirconia is ok)
5. Keep under 60 characters

**Good Examples:**
- `14k-white-gold-round-diamond-solitaire-ring-front.jpg`
- `sterling-silver-amethyst-halo-pendant-necklace.jpg`
- `18k-rose-gold-diamond-eternity-band-worn.jpg`
- `platinum-cushion-sapphire-engagement-ring-detail.jpg`

**Bad Examples:**
- `IMG_4523.jpg` (camera filename)
- `product-1.jpg` (generic)
- `SKU-WG14D100-front.jpg` (SKU-based)
- `Ring.jpg` (uppercase, generic)

---

## Google Visual Search Optimization

For Google Lens and visual search:
1. **Primary image must be clean product-on-white** — Google Lens catalog requires this
2. **Product isolated** — No people wearing it in the primary image
3. **High contrast** — White gold/platinum on white background needs slight gray backdrop
4. **Consistent angle** — Same angle across all products in a category
5. **No composite/collage images** as primary — Single product per image

---

## Image Compression Guidelines for Jewelry

**The jewelry quality vs. file size tension:**
Jewelry requires more detail than most products (facets, inclusions, setting quality). Do NOT compress as aggressively as general e-commerce images.

| Image Type | Max File Size | Compression Setting |
|---|---|---|
| Product hero (WebP) | 200KB | Quality 85–90 |
| Product hero (JPEG) | 300KB | Quality 85–90 |
| Detail/macro (WebP) | 300KB | Quality 90–95 |
| Lifestyle (WebP) | 400KB | Quality 80–85 |
| Category banner | 200KB | Quality 80 |
| Thumbnails | 50KB | Quality 75 |

**Tools:**
- Squoosh (squoosh.app) — free, browser-based
- ImageOptim — Mac desktop app
- ShortPixel — WordPress/Shopify plugin
- Cloudinary — Enterprise CDN with auto-optimization

---

*JewelSEO v1.1.0 — reference file*
