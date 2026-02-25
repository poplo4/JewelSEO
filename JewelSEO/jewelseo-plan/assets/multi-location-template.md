# Multi-Location Jewelry Store SEO Template

**Store Type:** Jewelry chain with 2+ physical locations
**Use when:** Store has multiple retail locations

---

## Location Page Requirements

Each location needs a UNIQUE page with:
- Unique title: "[Store Name] [City/Neighborhood] — Jewelry Store"
- Unique content (not copy-paste of main location page)
- Full NAP (Name, Address, Phone)
- Store-specific hours
- Unique Google Maps embed for that location
- Location-specific photos (not same photos across all locations)
- Location-specific reviews (embed location's Google reviews)
- Local content mentions (neighborhood, nearby landmarks)
- Link to Google Business Profile for that location

**URL structure:**
- `/locations/[city]` or `/stores/[city]`
- NOT: `/location-1`, `/location-2`

---

## Multiple GBP Listings

Each location needs its own GBP:
- [ ] Separate GBP verified for each location
- [ ] Same chain name with location identifier
- [ ] Unique photos per location
- [ ] Same brand voice but location-specific content
- [ ] Location-specific schema per page

---

## Internal Linking

- Footer: Links to all location pages
- Homepage: Location selector if 3+ locations
- "Find a store near you" navigation element

---

## Schema for Multi-Location

```json
{
  "@context": "https://schema.org",
  "@type": "JewelryStore",
  "name": "[Store Name] — [City Location]",
  "branchOf": {
    "@type": "Organization",
    "name": "[Store Name]",
    "url": "[Main website URL]"
  },
  "address": { ... location-specific address ... }
}
```

---

*JewelSEO v1.1.0 — multi-location template*
