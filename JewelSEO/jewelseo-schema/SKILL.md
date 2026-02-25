# JewelSEO — Schema Markup Audit & Generation

**Sub-Skill:** jewelseo-schema
**Trigger:** `/jewelseo schema <url>`
**Reference Files:** jewelry-schema-types.md, diamond-4cs-reference.md
**Output:** Schema audit report + complete JSON-LD files ready to deploy

---

## OVERVIEW

This sub-skill audits all existing schema markup on a jewelry website and generates complete, valid JSON-LD schema for every page type. All output passes Google's Rich Results Test. Jewelry-specific properties are included beyond the minimum Google requirements.

---

## SCHEMA AUDIT CHECKS

### Phase 1 — Detect Existing Schema

Scan page for:
1. `<script type="application/ld+json">` tags
2. Microdata (`itemscope`, `itemtype`, `itemprop` attributes)
3. RDFa markup
4. Google Tag Manager dataLayer schema events

Report: What schema types are found, on which pages, any parsing errors.

### Phase 2 — Validate Each Schema Type Found

#### Product Schema Checks

**Check P1 — Required Properties**
- PASS: name, description, image, offers.price, offers.priceCurrency, offers.availability all present
- FAIL: Any required property missing → specify which one

**Check P2 — Jewelry-Specific Properties**
- PASS: material, color, and additionalProperty with karat/stone specs present
- WARNING: Only generic Product schema (missing jewelry context)

**Check P3 — Price Schema Accuracy**
- PASS: Schema price exactly matches visible page price
- FAIL: Prices differ by any amount
- FAIL: Price in schema but currency mismatch

**Check P4 — Availability Schema Accuracy**
- PASS: Schema availability matches actual page status (InStock/OutOfStock/PreOrder)
- FAIL: Schema says InStock but page says "Out of Stock"

**Check P5 — Image in Schema**
- PASS: Multiple image URLs in schema array (min 3)
- WARNING: Single image only
- FAIL: No image in schema

**Check P6 — AggregateRating**
- PASS: ratingValue + reviewCount present (if reviews on page)
- FAIL: Page has reviews but no AggregateRating in schema

**Check P7 — Offers Completeness**
- PASS: priceValidUntil, shippingDetails, hasMerchantReturnPolicy all present
- WARNING: Missing some rich result-eligible properties

#### LocalBusiness / JewelryStore Schema Checks

**Check L1 — Schema Type**
- PASS: `@type: "JewelryStore"` (most specific) — preferred
- WARNING: `@type: "LocalBusiness"` only (less specific)
- FAIL: No LocalBusiness schema on homepage/contact page

**Check L2 — Required Properties**
- PASS: name, address (with streetAddress, addressLocality, addressRegion, postalCode, addressCountry), telephone, openingHours, url, image all present
- FAIL: Any missing

**Check L3 — Address Matches GBP**
- PASS: Address in schema matches Google Business Profile exactly (NAP consistency)
- FAIL: Discrepancy detected

**Check L4 — Opening Hours**
- PASS: openingHoursSpecification with all days/times
- WARNING: Generic openingHours string (less precise than openingHoursSpecification)

**Check L5 — Coordinates (geo)**
- PASS: latitude/longitude present
- WARNING: Missing — reduces Local SEO schema strength

**Check L6 — priceRange**
- PASS: priceRange present ("$$$" or "$500-$50,000")
- WARNING: Missing (helps users and Google understand price segment)

#### BreadcrumbList Schema Checks

**Check B1 — Present on All Non-Homepage Pages**
- PASS: BreadcrumbList on all collection, product, blog, and service pages
- FAIL: Breadcrumb schema missing on indexed pages

**Check B2 — Matches Visible Breadcrumb**
- PASS: Schema breadcrumb exactly matches visible breadcrumb on page
- FAIL: Mismatch

**Check B3 — Item URLs Valid**
- PASS: All ListItem URLs return 200 status
- FAIL: Broken URLs in breadcrumb schema

#### FAQPage Schema Checks

**Check F1 — FAQ Schema on Relevant Pages**
- PASS: FAQPage schema on FAQ page, buying guide pages, and service pages
- FAIL: FAQ content exists but no schema

**Check F2 — Question/Answer Format**
- PASS: Each Question has acceptedAnswer with proper text
- FAIL: Truncated answers or malformed structure

#### Organization Schema Checks

**Check O1 — Organization Schema on Homepage**
- PASS: Organization schema with name, url, logo, sameAs (social profiles) present
- FAIL: No Organization schema

**Check O2 — Awards/Credentials**
- PASS: awards property includes industry certifications (GIA, Canadian Jewellers Assoc., etc.)
- WARNING: Missing awards/certifications that build E-E-A-T

#### Service Schema Checks

**Check S1 — Services Schema**
- PASS: Service schema on repair, custom design, appraisal pages
- FAIL: Services described in text but no schema markup

#### Review Schema Checks

**Check R1 — Review Schema Valid**
- PASS: Review items have author, reviewRating, datePublished
- FAIL: Anonymous reviews in schema (Google ignores reviews without identifiable author)

---

## SCHEMA GENERATION

When generating schemas, use the following templates. All output is valid JSON-LD.

### Complete Product Schema (Jewelry)

```json
{
  "@context": "https://schema.org",
  "@type": "Product",
  "name": "{{PRODUCT_NAME}}",
  "description": "{{DESCRIPTION_150_WORDS_MIN}}",
  "url": "{{PRODUCT_URL}}",
  "image": [
    "{{IMAGE_URL_FRONT}}",
    "{{IMAGE_URL_SIDE}}",
    "{{IMAGE_URL_DETAIL}}"
  ],
  "sku": "{{SKU}}",
  "gtin": "{{GTIN_OR_UPC_IF_AVAILABLE}}",
  "mpn": "{{MPN_IF_AVAILABLE}}",
  "brand": {
    "@type": "Brand",
    "name": "{{BRAND_NAME}}"
  },
  "material": "{{METAL_TYPE_AND_KARAT}}",
  "color": "{{METAL_COLOR}}",
  "audience": {
    "@type": "PeopleAudience",
    "suggestedGender": "{{unisex|female|male}}"
  },
  "additionalProperty": [
    {"@type": "PropertyValue", "name": "Metal Purity", "value": "{{KARAT_OR_PURITY}}"},
    {"@type": "PropertyValue", "name": "Metal Weight", "value": "{{METAL_WEIGHT_GRAMS}}g"},
    {"@type": "PropertyValue", "name": "Stone Type", "value": "{{STONE_SPECIES}}"},
    {"@type": "PropertyValue", "name": "Stone Origin", "value": "{{natural|lab-grown|synthetic}}"},
    {"@type": "PropertyValue", "name": "Stone Carat Weight", "value": "{{CARAT_WEIGHT}}ct"},
    {"@type": "PropertyValue", "name": "Stone Cut", "value": "{{CUT_STYLE}}"},
    {"@type": "PropertyValue", "name": "Stone Color Grade", "value": "{{COLOR_GRADE}}"},
    {"@type": "PropertyValue", "name": "Stone Clarity Grade", "value": "{{CLARITY_GRADE}}"},
    {"@type": "PropertyValue", "name": "Total Carat Weight", "value": "{{TCW}}ct"},
    {"@type": "PropertyValue", "name": "Ring Size Range", "value": "{{SIZE_RANGE}}"},
    {"@type": "PropertyValue", "name": "Setting Style", "value": "{{SETTING_TYPE}}"},
    {"@type": "PropertyValue", "name": "Certification", "value": "{{CERT_BODY}}"},
    {"@type": "PropertyValue", "name": "Certificate Number", "value": "{{CERT_NUMBER}}"},
    {"@type": "PropertyValue", "name": "Customizable", "value": "{{Yes|No}}"},
    {"@type": "PropertyValue", "name": "Condition", "value": "{{New|Pre-Owned|Vintage|Estate}}"},
    {"@type": "PropertyValue", "name": "Hallmark", "value": "{{HALLMARK_DESCRIPTION}}"},
    {"@type": "PropertyValue", "name": "Country of Manufacture", "value": "{{COUNTRY}}"}
  ],
  "itemCondition": "https://schema.org/NewCondition",
  "offers": {
    "@type": "Offer",
    "url": "{{PRODUCT_URL}}",
    "priceCurrency": "CAD",
    "price": "{{PRICE_NUMERIC}}",
    "priceValidUntil": "{{ONE_YEAR_FROM_NOW}}",
    "availability": "https://schema.org/InStock",
    "itemCondition": "https://schema.org/NewCondition",
    "seller": {
      "@type": "Organization",
      "name": "{{STORE_NAME}}"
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
    "ratingValue": "{{AVG_RATING}}",
    "reviewCount": "{{REVIEW_COUNT}}",
    "bestRating": "5",
    "worstRating": "1"
  },
  "review": [
    {
      "@type": "Review",
      "reviewRating": {
        "@type": "Rating",
        "ratingValue": "5",
        "bestRating": "5"
      },
      "name": "{{REVIEW_TITLE}}",
      "author": {
        "@type": "Person",
        "name": "{{REVIEWER_NAME}}"
      },
      "datePublished": "{{REVIEW_DATE}}",
      "reviewBody": "{{REVIEW_TEXT}}"
    }
  ]
}
```

### JewelryStore LocalBusiness Schema

```json
{
  "@context": "https://schema.org",
  "@type": "JewelryStore",
  "name": "{{STORE_NAME}}",
  "alternateName": "{{ALTERNATE_NAME_IF_ANY}}",
  "description": "{{STORE_DESCRIPTION_150_WORDS}}",
  "url": "{{WEBSITE_URL}}",
  "logo": "{{LOGO_URL}}",
  "image": [
    "{{STOREFRONT_IMAGE}}",
    "{{INTERIOR_IMAGE}}",
    "{{TEAM_IMAGE}}"
  ],
  "telephone": "{{PHONE_WITH_COUNTRY_CODE}}",
  "email": "{{EMAIL}}",
  "address": {
    "@type": "PostalAddress",
    "streetAddress": "{{STREET_ADDRESS}}",
    "addressLocality": "{{CITY}}",
    "addressRegion": "{{PROVINCE_ABBREV}}",
    "postalCode": "{{POSTAL_CODE}}",
    "addressCountry": "CA"
  },
  "geo": {
    "@type": "GeoCoordinates",
    "latitude": "{{LATITUDE}}",
    "longitude": "{{LONGITUDE}}"
  },
  "openingHoursSpecification": [
    {"@type": "OpeningHoursSpecification", "dayOfWeek": "Monday", "opens": "10:00", "closes": "18:00"},
    {"@type": "OpeningHoursSpecification", "dayOfWeek": "Tuesday", "opens": "10:00", "closes": "18:00"},
    {"@type": "OpeningHoursSpecification", "dayOfWeek": "Wednesday", "opens": "10:00", "closes": "18:00"},
    {"@type": "OpeningHoursSpecification", "dayOfWeek": "Thursday", "opens": "10:00", "closes": "18:00"},
    {"@type": "OpeningHoursSpecification", "dayOfWeek": "Friday", "opens": "10:00", "closes": "18:00"},
    {"@type": "OpeningHoursSpecification", "dayOfWeek": "Saturday", "opens": "10:00", "closes": "17:00"},
    {"@type": "OpeningHoursSpecification", "dayOfWeek": "Sunday", "opens": "12:00", "closes": "16:00"}
  ],
  "priceRange": "{{PRICE_RANGE_DESCRIPTOR}}",
  "currenciesAccepted": "CAD, USD",
  "paymentAccepted": "Cash, Credit Card, Debit, Interac, Financing",
  "areaServed": {
    "@type": "City",
    "name": "{{CITY_NAME}}"
  },
  "hasMap": "{{GOOGLE_MAPS_URL}}",
  "sameAs": [
    "{{GOOGLE_BUSINESS_PROFILE_URL}}",
    "{{FACEBOOK_URL}}",
    "{{INSTAGRAM_URL}}",
    "{{PINTEREST_URL}}",
    "{{YOUTUBE_URL}}",
    "{{YELP_URL}}"
  ],
  "award": [
    "{{AWARD_1}}",
    "{{AWARD_2}}"
  ],
  "member": {
    "@type": "Organization",
    "name": "Canadian Jewellers Association"
  },
  "knowsAbout": [
    "Fine Jewelry",
    "Diamond Grading",
    "Custom Jewelry Design",
    "Jewelry Repair",
    "Gemology",
    "Gold and Platinum Smithing"
  ],
  "makesOffer": [
    {
      "@type": "Offer",
      "itemOffered": {
        "@type": "Service",
        "name": "Custom Jewelry Design",
        "description": "Bespoke jewelry design service from concept to creation"
      }
    },
    {
      "@type": "Offer",
      "itemOffered": {
        "@type": "Service",
        "name": "Jewelry Repair",
        "description": "Professional jewelry repair including resizing, soldering, stone setting, and rhodium plating"
      }
    },
    {
      "@type": "Offer",
      "itemOffered": {
        "@type": "Service",
        "name": "Jewelry Appraisal",
        "description": "Professional jewelry appraisal for insurance, estate, and resale purposes"
      }
    }
  ]
}
```

### Organization Schema (Homepage)

```json
{
  "@context": "https://schema.org",
  "@type": "Organization",
  "name": "{{STORE_NAME}}",
  "url": "{{WEBSITE_URL}}",
  "logo": {
    "@type": "ImageObject",
    "url": "{{LOGO_URL}}",
    "width": 300,
    "height": 100
  },
  "foundingDate": "{{FOUNDING_YEAR}}",
  "description": "{{COMPANY_DESCRIPTION}}",
  "email": "{{EMAIL}}",
  "telephone": "{{PHONE}}",
  "address": {
    "@type": "PostalAddress",
    "addressLocality": "{{CITY}}",
    "addressRegion": "{{PROVINCE}}",
    "addressCountry": "CA"
  },
  "sameAs": [
    "{{FACEBOOK_URL}}",
    "{{INSTAGRAM_URL}}",
    "{{PINTEREST_URL}}",
    "{{LINKEDIN_URL}}",
    "{{GOOGLE_BUSINESS_URL}}"
  ],
  "contactPoint": {
    "@type": "ContactPoint",
    "contactType": "customer service",
    "telephone": "{{PHONE}}",
    "email": "{{EMAIL}}",
    "availableLanguage": ["English", "French"],
    "areaServed": "CA"
  },
  "award": ["{{CERTIFICATIONS_AND_AWARDS}}"],
  "hasCredential": {
    "@type": "EducationalOccupationalCredential",
    "credentialCategory": "certificate",
    "name": "{{GIA_OR_OTHER_CERT}}"
  }
}
```

### FAQPage Schema (Jewelry Content)

```json
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {
      "@type": "Question",
      "name": "What is the difference between 14K and 18K gold?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "14K gold contains 58.3% pure gold and 41.7% alloy metals, making it more durable and affordable. 18K gold contains 75% pure gold and 25% alloy, giving it a richer color and higher value but slightly less durability. For everyday jewelry like engagement rings, 14K is often recommended for its durability. 18K is preferred for special occasion pieces and higher-end fine jewelry."
      }
    },
    {
      "@type": "Question",
      "name": "How do I choose the right diamond?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "Diamonds are graded on the 4Cs: Cut (most important — affects brilliance), Color (D-Z scale, D being colorless), Clarity (FL to I3, measuring inclusions), and Carat Weight (size). For the best value, prioritize Cut quality first, then choose a Color grade of G-H (near-colorless, appears white to the naked eye), Clarity of VS2-SI1 (inclusions not visible to naked eye), and the Carat that fits your budget."
      }
    },
    {
      "@type": "Question",
      "name": "What is the difference between lab-grown and natural diamonds?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "Lab-grown diamonds are chemically, physically, and optically identical to natural diamonds — they are real diamonds. The difference is origin: natural diamonds form over billions of years underground, while lab-grown diamonds are created in controlled environments in weeks. Lab-grown diamonds typically cost 60-80% less than natural diamonds of equivalent quality. Natural diamonds may hold more resale value historically, though the market is evolving."
      }
    },
    {
      "@type": "Question",
      "name": "How do I find my ring size?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "The most accurate way to find your ring size is to visit a jeweler to be measured with a ring sizer. At home, you can wrap a thin strip of paper around your finger, mark where it overlaps, measure the length in millimeters, and compare to a ring size chart. For reference: a 6mm circumference is approximately a US size 6. Fingers are slightly larger in the afternoon and in warm weather, so measure accordingly."
      }
    }
  ]
}
```

### BreadcrumbList Schema

```json
{
  "@context": "https://schema.org",
  "@type": "BreadcrumbList",
  "itemListElement": [
    {
      "@type": "ListItem",
      "position": 1,
      "name": "Home",
      "item": "{{HOMEPAGE_URL}}"
    },
    {
      "@type": "ListItem",
      "position": 2,
      "name": "{{COLLECTION_NAME}}",
      "item": "{{COLLECTION_URL}}"
    },
    {
      "@type": "ListItem",
      "position": 3,
      "name": "{{PRODUCT_NAME}}",
      "item": "{{PRODUCT_URL}}"
    }
  ]
}
```

### Service Schema (Jewelry Services)

```json
{
  "@context": "https://schema.org",
  "@type": "Service",
  "serviceType": "Jewelry Repair",
  "name": "{{SERVICE_NAME}}",
  "description": "{{SERVICE_DESCRIPTION}}",
  "provider": {
    "@type": "JewelryStore",
    "name": "{{STORE_NAME}}",
    "url": "{{WEBSITE_URL}}"
  },
  "areaServed": {
    "@type": "City",
    "name": "{{CITY}}"
  },
  "availableChannel": {
    "@type": "ServiceChannel",
    "serviceLocation": {
      "@type": "Place",
      "address": {
        "@type": "PostalAddress",
        "streetAddress": "{{ADDRESS}}",
        "addressLocality": "{{CITY}}",
        "addressRegion": "{{PROVINCE}}",
        "postalCode": "{{POSTAL_CODE}}",
        "addressCountry": "CA"
      }
    }
  },
  "hasOfferCatalog": {
    "@type": "OfferCatalog",
    "name": "Jewelry Services",
    "itemListElement": [
      {"@type": "Offer", "itemOffered": {"@type": "Service", "name": "Ring Resizing"}},
      {"@type": "Offer", "itemOffered": {"@type": "Service", "name": "Chain Soldering"}},
      {"@type": "Offer", "itemOffered": {"@type": "Service", "name": "Stone Setting"}},
      {"@type": "Offer", "itemOffered": {"@type": "Service", "name": "Rhodium Plating"}},
      {"@type": "Offer", "itemOffered": {"@type": "Service", "name": "Prong Re-Tipping"}},
      {"@type": "Offer", "itemOffered": {"@type": "Service", "name": "Pearl Restringing"}},
      {"@type": "Offer", "itemOffered": {"@type": "Service", "name": "Engraving"}},
      {"@type": "Offer", "itemOffered": {"@type": "Service", "name": "Jewelry Appraisal"}}
    ]
  }
}
```

---

## VALIDATION CHECKLIST

After generating any schema, verify:
- [ ] Valid JSON (no syntax errors)
- [ ] `@context` is `"https://schema.org"`
- [ ] `@type` is appropriate and specific (JewelryStore, not just LocalBusiness)
- [ ] All required properties by Google documentation are present
- [ ] No price mismatches with visible page content
- [ ] All URLs are absolute (not relative)
- [ ] Image URLs are accessible (return 200)
- [ ] Dates in ISO 8601 format (YYYY-MM-DD)
- [ ] Telephone in E.164 format (+1XXXXXXXXXX for Canada)
- [ ] Review authors are named (not "anonymous")
- [ ] Currency codes use ISO 4217 (CAD, USD)

---

*JewelSEO v1.1.0 — jewelseo-schema sub-skill*
