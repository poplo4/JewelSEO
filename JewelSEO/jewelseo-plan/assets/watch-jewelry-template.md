# Watch + Jewelry Store SEO Template

**Store Type:** Combined Watch and Jewelry Retailer
**Use when:** Store sells both watches and jewelry

---

## SEO Architecture Decision

Watches and jewelry serve different customer intents. Avoid mixing:
- Keep watch collections and jewelry collections clearly separated in navigation
- Consider separate collection hierarchies: /watches/ and /jewelry/

---

## Additional Keywords (Watches)

- watch store [city]
- luxury watches [city]
- watch repair [city]
- watch battery replacement [city]
- watch band replacement [city]
- [Brand] watches [city] (if authorized dealer)

---

## Watch-Specific Schema

```json
{
  "@type": "Product",
  "name": "[Watch Name]",
  "category": "Apparel & Accessories > Jewelry > Watches",
  "additionalProperty": [
    {"@type": "PropertyValue", "name": "Movement", "value": "Swiss Automatic"},
    {"@type": "PropertyValue", "name": "Case Material", "value": "316L Stainless Steel"},
    {"@type": "PropertyValue", "name": "Case Diameter", "value": "41mm"},
    {"@type": "PropertyValue", "name": "Water Resistance", "value": "100m / 10ATM"},
    {"@type": "PropertyValue", "name": "Strap", "value": "Genuine Leather"},
    {"@type": "PropertyValue", "name": "Crystal", "value": "Sapphire Crystal"}
  ]
}
```

---

## Watch Service Content

1. **Watch Service FAQ** — "How often should I service my watch?"
2. **Watch Battery Guide** — How long do batteries last by brand/type
3. **Watch Water Resistance Guide** — What ATM ratings mean
4. **Watch Brand Education** — If authorized dealer, brand education content

---

*JewelSEO v1.1.0 — watch + jewelry template*
