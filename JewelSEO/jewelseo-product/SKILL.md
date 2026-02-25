# JewelSEO — Product Page Deep Analysis

**Sub-Skill:** jewelseo-product
**Trigger:** `/jewelseo product <url>`
**Reference Files:** jewelry-schema-types.md, metal-purity-reference.md, gemstone-reference.md
**Output:** Focused product page audit report + generated JSON-LD + optimized description

---

## OVERVIEW

The product sub-skill performs a deep dive into a jewelry product page, checking every SEO element specific to jewelry e-commerce. It also generates an optimized product description and complete Product JSON-LD schema ready to copy-paste.

---

## CHECKS (Pass/Fail/Warning Criteria)

### 1. Product Title Analysis

**Check 1.1 — Title Contains Material**
- PASS: Title includes metal type (14K Gold, Sterling Silver, Platinum, Rose Gold, etc.)
- FAIL: Title missing metal type entirely
- Fix: Prepend metal type — "14K White Gold [Rest of Title]"

**Check 1.2 — Title Contains Stone (if applicable)**
- PASS: Title includes gemstone (Diamond, Sapphire, Emerald, Ruby, Moissanite, etc.)
- FAIL: Title is generic like "Solitaire Ring"
- Fix: "1.0ct Round Diamond Solitaire Ring in 14K White Gold"

**Check 1.3 — Title Contains Product Type**
- PASS: Ring, Necklace, Bracelet, Earrings, Pendant, Brooch, Anklet, etc. included
- FAIL: Type missing or ambiguous
- Fix: Add explicit product type as last element of title

**Check 1.4 — Title Length**
- PASS: 50-70 characters (Google shows ~60 chars)
- WARNING: 40-49 or 71-80 characters
- FAIL: Under 40 or over 80 characters

**Check 1.5 — Title Keyword Order**
- PASS: Most important keywords first (material + stone + type)
- WARNING: Brand name first (wastes prime real estate)
- FAIL: Random order, no keyword strategy

**Ideal Title Formula:**
```
[Carat Weight] [Cut] [Stone] [Metal Type] [Karat] [Product Type] - [Brand Name]
Example: "1.5ct Round Diamond 14K White Gold Solitaire Engagement Ring - Pulpo Jewelry"
```

---

### 2. H1 Heading Analysis

**Check 2.1 — H1 Present**
- PASS: Exactly one H1 on page
- FAIL: No H1 or multiple H1s

**Check 2.2 — H1 Distinct from Title Tag**
- PASS: H1 uses different phrasing (can be more descriptive/branded)
- WARNING: H1 identical to title tag (missed opportunity for secondary keyword)

**Check 2.3 — H1 Content Quality**
- PASS: H1 includes product type and key attribute
- FAIL: H1 is just brand name or generic text like "Product Details"

---

### 3. Product Description Analysis

**Check 3.1 — Minimum Word Count**
- PASS: 150+ words
- WARNING: 100-149 words
- FAIL: Under 100 words

**Check 3.2 — Materials Mentioned**
- PASS: Specific metal mentioned with purity (not just "gold" — must say "14K yellow gold" or "18K rose gold")
- FAIL: Vague material references

**Check 3.3 — Stone Specifications**
- PASS: Cut, color, clarity, carat weight mentioned for diamond; species/variety for colored stones
- WARNING: Only some specs present
- FAIL: No stone specifications

**Check 3.4 — Dimensions/Measurements**
- PASS: Ring size range, chain length, pendant size, bracelet length, etc. specified
- FAIL: No measurements

**Check 3.5 — Uniqueness Check**
- PASS: Description appears unique (not found verbatim on manufacturer/supplier sites)
- FAIL: Duplicate content detected from supplier/manufacturer
- Fix: Rewrite using the generated description template below

**Check 3.6 — Keyword Inclusion**
- PASS: Primary keyword appears in first 100 words
- WARNING: Primary keyword appears only in second half of description
- FAIL: Primary keyword absent from description

**Check 3.7 — Emotional/Storytelling Elements**
- PASS: Description evokes emotion, occasion, or craftsmanship story
- WARNING: Purely technical, no emotional appeal
- FAIL: Description reads like a spec sheet only

---

### 4. Pricing & Availability

**Check 4.1 — Price Displayed**
- PASS: Price clearly visible on page
- FAIL: Price hidden (requires login, "call for price")
- WARNING: Price shown but not in CAD/USD clearly labelled

**Check 4.2 — Price Schema Match**
- PASS: Visible price exactly matches schema price
- FAIL: Mismatch between displayed and schema price
- WARNING: Currency mismatch

**Check 4.3 — Availability Status**
- PASS: Clear "In Stock", "Made to Order (X weeks)", or "Custom Order" status
- FAIL: No availability information
- WARNING: Ambiguous "Available" without timeframe for custom items

**Check 4.4 — Financing Options**
- PASS: Financing/layaway options visible on product page
- WARNING: Financing exists but not visible on product page
- FAIL: No financing mentioned (missed conversion opportunity for high-ticket items)

---

### 5. Image Analysis

**Check 5.1 — Minimum Image Count**
- PASS: 3+ images (front, side, detail/worn)
- WARNING: 2 images
- FAIL: 1 image

**Check 5.2 — Alt Text Quality**
- PASS: Alt text includes metal type + stone + product type + context
  - Example: `alt="14K white gold diamond solitaire engagement ring, 1ct round brilliant, worn on hand"`
- WARNING: Alt text present but generic ("jewelry ring", "product image")
- FAIL: Missing alt text OR alt text is filename

**Check 5.3 — Image File Names**
- PASS: Descriptive file names (14k-white-gold-diamond-solitaire-ring.jpg)
- FAIL: Non-descriptive names (IMG_4523.jpg, product-1.jpg, SKU39281.jpg)

**Check 5.4 — Lifestyle/Worn Shots**
- PASS: At least one lifestyle image (worn on hand, styled with outfit, etc.)
- WARNING: All images are product-on-white only
- FAIL: Images are poor quality or blurry

**Check 5.5 — Image Dimensions**
- PASS: Images are minimum 1000×1000px (required for zoom functionality)
- WARNING: 800-999px
- FAIL: Under 800px (insufficient for detail views critical in jewelry)

**Check 5.6 — Image Format**
- PASS: WebP served with JPEG fallback
- WARNING: JPEG only (no modern format)
- FAIL: PNG for photos (huge file sizes), BMP, TIFF, or GIF for static images

---

### 6. Product Variants & Canonicalization

**Check 6.1 — Variant URL Strategy**
- PASS: All variants use canonical to main product page
- FAIL: Each variant is a separate page without canonical
- FAIL: Variant URLs indexed independently creating duplicate content

**Check 6.2 — Variant Content Differentiation**
- PASS: Each variant page/section has unique descriptive content
- FAIL: All variants share identical descriptions
- Fix: Add variant-specific content (e.g., "In 18K rose gold, this piece takes on a warm, romantic tone...")

---

### 7. Trust & Certification Elements

**Check 7.1 — Certification Information**
- PASS: GIA/IGI/AGS certificate number visible or linked for certified diamonds
- WARNING: Certification mentioned but no certificate number/link
- FAIL: No certification information for certified stones

**Check 7.2 — Hallmark/Purity Stamps**
- PASS: Hallmark/purity stamp described or shown in images
- WARNING: Mentioned in description only, no image proof

**Check 7.3 — Return Policy Linked**
- PASS: Return/exchange policy link visible on product page
- WARNING: Policy mentioned but not linked from product page
- FAIL: No return information on product page (legal risk + conversion killer)

**Check 7.4 — Reviews/Ratings**
- PASS: Customer reviews visible on page AND schema AggregateRating present
- WARNING: Reviews exist but no schema markup
- FAIL: No reviews or reviews blocked from indexing

---

### 8. Complementary Content

**Check 8.1 — Related Products**
- PASS: Related/complementary products shown (matching earrings for a necklace, band for engagement ring)
- FAIL: No related products shown

**Check 8.2 — Care Instructions**
- PASS: Care instructions present (at minimum a link to care guide)
- WARNING: Generic care instructions not specific to metal/stone type
- FAIL: No care instructions

**Check 8.3 — Breadcrumb Navigation**
- PASS: Visible breadcrumb with schema markup
- WARNING: Breadcrumb visible but no BreadcrumbList schema
- FAIL: No breadcrumb navigation

**Check 8.4 — Cross-Sell Elements**
- PASS: Gift wrapping, warranty, engraving, ring sizing, or extended protection plan offered on product page
- WARNING: These services exist but not shown on product page
- FAIL: No cross-sell elements

---

### 9. URL Structure

**Check 9.1 — URL Readability**
- PASS: Clean, descriptive URL
  - GOOD: `/products/14k-white-gold-diamond-solitaire-ring`
  - GOOD: `/products/diamond-engagement-rings/solitaire-1ct`
- WARNING: URL contains some parameters but is still readable
- FAIL: URL contains SKU codes or random strings
  - BAD: `/products/JPSKU-39281`
  - BAD: `/p?id=4523&cat=rings&color=white`

**Check 9.2 — URL Length**
- PASS: Under 75 characters
- WARNING: 76-100 characters
- FAIL: Over 100 characters

---

### 10. Schema Markup

**Check 10.1 — Product Schema Present**
- PASS: `@type: "Product"` in JSON-LD on page
- FAIL: No Product schema
- Fix: Use generated schema below

**Check 10.2 — Required Properties Present**
- PASS: name, description, image, offers (price, currency, availability), brand all present
- FAIL: Missing any required property

**Check 10.3 — Jewelry-Specific Properties**
- PASS: material, color, additionalProperty (for karat, stone specs, dimensions) included
- WARNING: Only generic Product schema without jewelry specifics

**Check 10.4 — AggregateRating in Schema**
- PASS: ratingValue, reviewCount present (if reviews exist on page)
- FAIL: Reviews on page but not in schema

---

## GENERATED OUTPUT

### Generated Product Description Template

When product description scores FAIL or WARNING, generate:

```
[Product Name in Full] is a stunning example of fine jewelry craftsmanship.
Expertly handcrafted in [Karat] [Metal Color] gold, this [Product Type] features
[Stone Description: Carat Weight, Cut, Color, Clarity] [Stone Type], carefully
selected for [Key Quality Attribute].

[Emotional hook — occasion, sentiment, story]

Specifications:
• Metal: [Karat] [Metal Color] Gold ([Weight]g)
• [Stone]: [Carat] ct, [Cut] cut, [Color], [Clarity]
• [Certification if applicable]: [Cert Body] Certified (#[Cert Number])
• Dimensions: [Dimensions]
• Available sizes: [Size Range]
• Total Carat Weight: [TCW]
• Finish: [Finish Type — polished, hammered, brushed, etc.]

[Craftsmanship paragraph — how it's made, what makes it special]

[Care instructions specific to metal/stone type]

[Call to action — custom options, sizing, engraving available]
```

### Generated Product JSON-LD Schema

```json
{
  "@context": "https://schema.org",
  "@type": "Product",
  "name": "[Product Name]",
  "description": "[Product Description]",
  "image": [
    "[Image URL 1]",
    "[Image URL 2]",
    "[Image URL 3]"
  ],
  "sku": "[SKU]",
  "brand": {
    "@type": "Brand",
    "name": "[Brand Name]"
  },
  "material": "[Metal Type and Karat]",
  "color": "[Metal Color]",
  "additionalProperty": [
    {
      "@type": "PropertyValue",
      "name": "Metal Purity",
      "value": "[e.g., 14K, 18K, 925 Sterling]"
    },
    {
      "@type": "PropertyValue",
      "name": "Stone Type",
      "value": "[e.g., Natural Diamond, Lab Diamond, Sapphire]"
    },
    {
      "@type": "PropertyValue",
      "name": "Stone Carat Weight",
      "value": "[e.g., 1.0ct]"
    },
    {
      "@type": "PropertyValue",
      "name": "Stone Cut",
      "value": "[e.g., Round Brilliant, Princess, Cushion]"
    },
    {
      "@type": "PropertyValue",
      "name": "Stone Color Grade",
      "value": "[e.g., G, H, I]"
    },
    {
      "@type": "PropertyValue",
      "name": "Stone Clarity Grade",
      "value": "[e.g., VS1, SI1, VS2]"
    },
    {
      "@type": "PropertyValue",
      "name": "Ring Size Range",
      "value": "[e.g., 4-10, Half sizes available]"
    },
    {
      "@type": "PropertyValue",
      "name": "Certification",
      "value": "[e.g., GIA Certified]"
    },
    {
      "@type": "PropertyValue",
      "name": "Certificate Number",
      "value": "[e.g., GIA 2345678901]"
    },
    {
      "@type": "PropertyValue",
      "name": "Condition",
      "value": "New"
    }
  ],
  "offers": {
    "@type": "Offer",
    "url": "[Product URL]",
    "priceCurrency": "CAD",
    "price": "[Price]",
    "priceValidUntil": "[Date one year from now]",
    "availability": "https://schema.org/InStock",
    "itemCondition": "https://schema.org/NewCondition",
    "seller": {
      "@type": "Organization",
      "name": "[Store Name]"
    },
    "shippingDetails": {
      "@type": "OfferShippingDetails",
      "shippingRate": {
        "@type": "MonetaryAmount",
        "value": "0",
        "currency": "CAD"
      },
      "shippingDestination": {
        "@type": "DefinedRegion",
        "addressCountry": "CA"
      },
      "deliveryTime": {
        "@type": "ShippingDeliveryTime",
        "businessDays": {
          "@type": "OpeningHoursSpecification",
          "dayOfWeek": ["Monday","Tuesday","Wednesday","Thursday","Friday"]
        },
        "cutoffTime": "15:00:00-07:00",
        "handlingTime": {
          "@type": "QuantitativeValue",
          "minValue": 1,
          "maxValue": 3,
          "unitCode": "DAY"
        },
        "transitTime": {
          "@type": "QuantitativeValue",
          "minValue": 2,
          "maxValue": 7,
          "unitCode": "DAY"
        }
      }
    },
    "hasMerchantReturnPolicy": {
      "@type": "MerchantReturnPolicy",
      "applicableCountry": "CA",
      "returnPolicyCategory": "https://schema.org/MerchantReturnFiniteReturnWindow",
      "merchantReturnDays": 30,
      "returnMethod": "https://schema.org/ReturnByMail",
      "returnFees": "https://schema.org/FreeReturn"
    }
  },
  "aggregateRating": {
    "@type": "AggregateRating",
    "ratingValue": "[Average Rating]",
    "reviewCount": "[Total Reviews]",
    "bestRating": "5",
    "worstRating": "1"
  }
}
```

---

## SCORING

| Score Range | Meaning |
|---|---|
| 90-100 | Excellent product page — industry-leading |
| 75-89 | Good — minor improvements needed |
| 60-74 | Average — several important gaps |
| 40-59 | Below average — major SEO issues |
| Under 40 | Critical — fundamental product page problems |

---

*JewelSEO v1.1.0 — jewelseo-product sub-skill*
