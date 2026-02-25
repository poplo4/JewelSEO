# Google Merchant Center — Jewelry Optimization Guide

**Used by:** jewelseo-shopify, jewelseo-platform
**Purpose:** Optimize product data feeds for Google Shopping specific to jewelry

---

## Required Attributes for Jewelry in Google Merchant Center

| Attribute | Required | Best Practice for Jewelry |
|---|---|---|
| id | YES | Use SKU or product handle |
| title | YES | [Karat] [Metal] [Stone] [Product Type] |
| description | YES | 150+ words, unique, keyword-rich |
| link | YES | Canonical product URL |
| image_link | YES | Clean white background, 1000×1000px minimum |
| availability | YES | in_stock / out_of_stock / preorder |
| price | YES | Include currency code (CAD or USD) |
| brand | YES | Your store name or designer brand |
| condition | YES | new (or used/refurbished for estate) |
| gtin OR mpn+brand | YES (one required) | Barcode/UPC or internal part number |

## Recommended Attributes for Jewelry

| Attribute | Benefit | Example |
|---|---|---|
| material | Better product targeting | "14K Yellow Gold" |
| color | Color-based shopping filters | "Yellow Gold" |
| size | Ring size targeting | "7" |
| size_type | Clarifies size meaning | "regular" |
| additional_image_link | More images in ads | Lifestyle, detail, side views |
| sale_price | Sale pricing | Numeric price with currency |
| product_highlight | Key features in ads | "GIA Certified Diamond" |
| google_product_category | Required for jewelry | See categories below |
| product_type | Internal categorization | "Engagement Rings > Diamond Solitaire" |

---

## Google Product Category Taxonomy for Jewelry

Use exact Google taxonomy IDs:

| Jewelry Type | Google Category | ID |
|---|---|---|
| Rings (all) | Apparel & Accessories > Jewelry > Rings | 200 |
| Necklaces | Apparel & Accessories > Jewelry > Necklaces | 196 |
| Earrings | Apparel & Accessories > Jewelry > Earrings | 194 |
| Bracelets | Apparel & Accessories > Jewelry > Bracelets | 191 |
| Brooches/Pins | Apparel & Accessories > Jewelry > Brooches & Pins | 192 |
| Anklets | Apparel & Accessories > Jewelry > Anklets | 6463 |
| Charms | Apparel & Accessories > Jewelry > Charms & Pendants | 193 |
| Pendants | Apparel & Accessories > Jewelry > Charms & Pendants | 193 |
| Body Jewelry | Apparel & Accessories > Jewelry > Body Jewelry | 6461 |
| Watch Accessories | Apparel & Accessories > Jewelry > Watch Accessories | 201 |
| Watches | Apparel & Accessories > Watches | 201 |
| Jewelry Sets | Apparel & Accessories > Jewelry > Jewelry Sets | 195 |
| Loose Gemstones | Apparel & Accessories > Jewelry > Loose Gemstones | 2626 |

---

## Title Optimization for Google Shopping

### Formula:
`[Karat] [Metal Color] [Metal Type] [Stone/Carat] [Cut] [Product Type]`

### Examples:
- `14K White Gold 1ct Round Diamond Solitaire Engagement Ring`
- `Sterling Silver Blue Sapphire Halo Pendant Necklace`
- `18K Rose Gold Diamond Tennis Bracelet`
- `Platinum 3ct Cushion Diamond Engagement Ring GIA Certified`
- `10K Yellow Gold Pearl Drop Earrings`

### Title Mistakes to Avoid:
- Generic: "Beautiful Diamond Ring" (no karat, no cut, no carat)
- Brand-first: "[Brand Name] — Diamond Ring" (brand name wastes title space)
- Too long: Over 150 characters (gets truncated in ads)
- All caps: "14K WHITE GOLD DIAMOND RING" (looks spammy)

---

## GTIN (Barcode) for Jewelry

### The Challenge:
Most independent jeweler products don't have GTINs (barcodes) unless they come from a major supplier with UPC codes.

### Solutions:
1. **Supplier-assigned GTIN:** If using Stuller, RapNet, or similar — use their GTIN
2. **Brand + MPN:** Use your store brand as brand + internal SKU as mpn
3. **Identifier exists: false** — Setting `identifier_exists: FALSE` tells Google you legitimately don't have a GTIN
   - Use for: custom pieces, handmade items, vintage/estate jewelry
   - Note: Products without GTINs may have lower Shopping visibility

### For Custom/Handmade Jewelry:
```
identifier_exists: FALSE
brand: [Store Name]
mpn: [Internal SKU]
```

---

## Image Requirements for Google Shopping (Jewelry)

| Requirement | Minimum | Ideal |
|---|---|---|
| Resolution | 100×100px | 1000×1000px |
| File size | Under 16MB | Under 1MB |
| Background | White or light | Pure white (#FFFFFF) |
| Product fill | 75%+ of frame | 80–90% of frame |
| Format | JPEG, PNG, WebP | JPEG or WebP |

**Critical for jewelry:**
- NO text overlay (price, "sale", brand name) on Shopping images
- NO watermarks on Shopping images
- NO placeholder images
- Clean jewelry on clean background performs best in Google Visual Search too

---

## Feed Refresh Frequency

| Content type | Recommended refresh |
|---|---|
| Price changes | Daily (or real-time via Content API) |
| Availability changes | Daily |
| New products | Daily |
| Product descriptions | Monthly or on change |

**Shopify:** Auto-syncs to Merchant Center if using Google channel app — verify sync frequency in app settings.

---

*JewelSEO v1.1.0 — reference file*
