# Jewelry Repair Shop SEO Template

**Store Type:** Jewelry Repair Specialist
**Use when:** Store offers jewelry repair as primary or major service

---

## Primary Keywords

- jewelry repair [city]
- ring repair [city]
- chain repair [city]
- jewelry restoration [city]
- ring resizing [city]
- jewelry appraisal [city]
- watch repair [city] (if offered)

---

## Service Pages (Each Needs Dedicated Page)

1. **Ring Resizing** — "How much does ring resizing cost in [city]?"
2. **Chain/Necklace Repair** — Soldering, clasp replacement, link replacement
3. **Stone Setting Repair** — Loose stones, prong re-tipping, bezel repair
4. **Rhodium Plating** — "When should I re-plate white gold?"
5. **Jewelry Cleaning & Polishing** — Professional ultrasonic + hand polish
6. **Engraving** — Ring engraving, watch engraving
7. **Jewelry Appraisal** — Insurance, estate, resale
8. **Pearl Restringing** — Process, timeline, cost
9. **Jewelry Restoration** — Antique/estate restoration
10. **Watch Repair** (if offered) — Battery, band, overhaul

---

## Repair-Specific Schema

```json
{
  "@type": "Service",
  "serviceType": "Jewelry Repair",
  "name": "Jewelry Repair Service",
  "description": "Professional jewelry repair including ring resizing, stone setting, chain soldering, rhodium plating, and engraving",
  "provider": { "@type": "JewelryStore", "name": "[Store Name]" },
  "hasOfferCatalog": {
    "@type": "OfferCatalog",
    "name": "Repair Services",
    "itemListElement": [
      {"@type": "Offer", "itemOffered": {"@type": "Service", "name": "Ring Resizing"}},
      {"@type": "Offer", "itemOffered": {"@type": "Service", "name": "Chain Repair"}},
      {"@type": "Offer", "itemOffered": {"@type": "Service", "name": "Stone Setting Repair"}},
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

## Content Priority for Repair Shops

1. **"What jewelry repairs can be done?" FAQ** — Most common repair questions
2. **Ring Resizing Guide** — "How does ring resizing work?"
3. **Jewelry Care Guide** — Prevention = trust building
4. **Before/After Gallery** — POWERFUL trust builder (with permission)
5. **Pricing Guide** — Ranges for common repairs (removes "call for price" friction)
6. **Turnaround Times** — Sets expectations, reduces anxiety
7. **"When is repair not worth it?"** — Honest content = trust

---

*JewelSEO v1.1.0 — jewelry repair template*
