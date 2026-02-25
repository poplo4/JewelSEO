# Jewelry Schema Types Reference

**Used by:** jewelseo-schema, jewelseo-product
**Purpose:** Complete reference for all Schema.org types applicable to jewelry businesses

---

## Schema Types for Jewelry Businesses

### Product (https://schema.org/Product)
**Use on:** Every product page
**Required properties:** name, description, image, offers
**Jewelry-specific recommended properties:**
- material (e.g., "14K Yellow Gold")
- color (e.g., "Yellow Gold")
- additionalProperty (for karat, stone specs, dimensions)
- audience
- brand
- sku, gtin, mpn
- aggregateRating, review

### JewelryStore (https://schema.org/JewelryStore)
**Use on:** Homepage, Contact page
**Parent type:** LocalBusiness > Store > JewelryStore
**Required properties:** name, address, telephone, url
**Recommended:** openingHoursSpecification, geo, priceRange, sameAs, award, image

### Organization (https://schema.org/Organization)
**Use on:** Homepage
**Purpose:** Define brand entity, link social profiles
**Key properties:** name, url, logo, sameAs, foundingDate, award, hasCredential

### Service (https://schema.org/Service)
**Use on:** Repair, Custom Design, Appraisal, Engraving pages
**Key properties:** serviceType, name, description, provider, areaServed, offers

### BreadcrumbList (https://schema.org/BreadcrumbList)
**Use on:** All non-homepage pages
**Structure:** itemListElement array of ListItem with position, name, item (URL)

### FAQPage (https://schema.org/FAQPage)
**Use on:** FAQ page, Buying guide pages, Service pages
**Structure:** mainEntity array of Question with acceptedAnswer

### AggregateRating (https://schema.org/AggregateRating)
**Use in:** Product schema as nested property
**Required:** ratingValue, reviewCount, bestRating, worstRating

### Review (https://schema.org/Review)
**Use in:** Product schema as nested property
**Required:** author (with name), reviewRating (with ratingValue), datePublished, reviewBody
**NOTE:** Anonymous reviews are ignored by Google — author name required

### VideoObject (https://schema.org/VideoObject)
**Use on:** Pages with embedded product or educational videos
**Required:** name, description, thumbnailUrl, uploadDate
**Recommended:** duration, contentUrl, embedUrl

### HowTo (https://schema.org/HowTo)
**Use on:** Care guides, sizing guides, cleaning tutorials
**Structure:** name, step (array of HowToStep)

### Event (https://schema.org/Event)
**Use on:** Trunk show pages, sale events, jewelry exhibitions
**Required:** name, startDate, location
**Recommended:** endDate, description, offers, organizer

### ItemList (https://schema.org/ItemList)
**Use on:** "Best engagement rings under $X" style pages
**Structure:** itemListElement array with ListItem, position, url

### Brand (https://schema.org/Brand)
**Use in:** Product schema as nested property
**Key properties:** name, url, logo, sameAs

### Offer (https://schema.org/Offer)
**Use in:** Product schema, Service schema
**Required:** price, priceCurrency, availability
**Recommended:** priceValidUntil, shippingDetails, hasMerchantReturnPolicy, seller

### OfferShippingDetails (https://schema.org/OfferShippingDetails)
**Use in:** Offer schema
**Structure:** shippingRate (MonetaryAmount), shippingDestination (DefinedRegion), deliveryTime (ShippingDeliveryTime)

### MerchantReturnPolicy (https://schema.org/MerchantReturnPolicy)
**Use in:** Offer schema
**Key properties:** applicableCountry, returnPolicyCategory, merchantReturnDays, returnMethod, returnFees

### CollectionPage (https://schema.org/CollectionPage)
**Use on:** Collection/category pages
**Key properties:** name, description, url, numberOfItems

---

## Common Availability Values

```
In stock:     https://schema.org/InStock
Out of stock: https://schema.org/OutOfStock
Pre-order:    https://schema.org/PreOrder
Made to order: https://schema.org/MadeToOrder
Back order:   https://schema.org/BackOrder
Discontinued: https://schema.org/Discontinued
```

## Common itemCondition Values

```
New:       https://schema.org/NewCondition
Pre-owned: https://schema.org/UsedCondition
Refurb:    https://schema.org/RefurbishedCondition
```

## Common returnPolicyCategory Values

```
Finite window:  https://schema.org/MerchantReturnFiniteReturnWindow
No returns:     https://schema.org/MerchantReturnNotPermitted
Unlimited:      https://schema.org/MerchantReturnUnlimitedWindow
```

---

*JewelSEO v1.1.0 — reference file*
