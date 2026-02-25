# JewelSEO — Supplier Integration SEO

**Sub-Skill:** jewelseo-suppliers
**Trigger:** `/jewelseo suppliers <url>`
**Reference Files:** supplier-feed-seo-guide.md
**Output:** Supplier content risk audit + duplicate content report + content differentiation strategy

---

## OVERVIEW

Many jewelry stores use supplier product feeds (Stuller, RapNet, Polygon, etc.) to populate their catalog. This is a massive SEO risk: if you use supplier-provided descriptions verbatim, your content is identical to potentially hundreds of other stores, causing Google to filter your pages from results. This sub-skill audits and resolves supplier content risks.

---

## SUPPLIER CONTENT CHECKS

### Section 1 — Duplicate Content Detection

**Check D1 — Product Description Uniqueness**
For each product page analyzed, take the first 50 words of the product description and search Google in quotes (`"[exact phrase]"`).

- PASS: No other sites found with identical description
- FAIL: 3+ other sites found with identical description (duplicate content confirmed)
- Fix: Rewrite all supplier-provided descriptions

**Check D2 — Product Title Uniqueness**
- PASS: Product titles are unique (even if base product is same supplier item)
- FAIL: Exact titles found on other retail sites

**Check D3 — Product Image Uniqueness**
- PASS: Site uses original photography or edited versions of supplier images
- FAIL: Exact supplier images used without modification
- WARNING: Supplier stock images used (Google can detect duplicate images)

**Check D4 — Scale of Duplicate Content**
Count: What percentage of products appear to use supplier content?
- Under 10%: Minor issue
- 10-50%: Significant issue — prioritized fix
- Over 50%: Critical — major SEO problem suppressing entire site

### Section 2 — Supplier Feed Data Quality

**Check F1 — Required Fields Populated**
Beyond supplier minimum, check these are fully populated:
- Product title (custom, not supplier default)
- Product description (unique, minimum 150 words)
- Multiple images (not just one supplier default image)
- Meta title and meta description
- Product URL handle (custom, descriptive)
- Price (matching supplier feed)
- Inventory status (accurate)
- Dimensions and specifications
- Certification information (GIA cert number if applicable)

**Check F2 — Data Enrichment Level**
- PASS: Product data significantly exceeds supplier minimum (custom description, multiple images, expanded specs)
- WARNING: Supplier data extended minimally (slightly reworded, same images)
- FAIL: Supplier data used as-is

**Check F3 — Price Accuracy**
- PASS: Website prices match supplier feed exactly (no discrepancies)
- FAIL: Price mismatch between website and any schema/feed

**Check F4 — Inventory Accuracy**
- PASS: Out-of-stock items either hidden or clearly marked as "Contact us" / "Made to Order"
- FAIL: Items marked as "In Stock" that are actually drop-ship items with variable availability

### Section 3 — Common Supplier Integrations

**Stuller Integration:**
- Check: Stuller product descriptions rewritten
- Check: Stuller images replaced or supplemented with original photography
- Check: Stuller-provided categories adapted to site taxonomy
- Check: Stuller item numbers not used as URL slugs

**RapNet/Diamond Feed Integration:**
- Check: Individual diamond pages use unique content frameworks
- Check: GIA certificate numbers and grading reports properly attributed
- Check: Diamond 4Cs data displayed but description text is unique
- Check: Diamond search tool pages handled for indexability (noindex faceted pages)

**EDGE Retail Academy / Polygon:**
- Check: Product catalog data enriched beyond system defaults
- Check: POS system sync doesn't override SEO fields

**Custom Wholesale Feeds:**
- Check: CSV/XML imports include custom content
- Check: API integrations allow for field mapping to SEO fields

---

## CONTENT DIFFERENTIATION STRATEGY

### Template: How to Make Supplier Products Unique

**Step 1 — Create Your Unique Description Framework:**

Use this template for every supplier product:

```
Opening Hook (1-2 sentences): [Emotional/occasion angle unique to this piece]

Materials Section: [Specific karat + metal type] + [Specific stone with cut/color/clarity/carat]
Craftsmanship Note: [Detail about setting style, finish, or technique — something the supplier description won't say]
Style/Occasion Context: [When to wear it, gift for what occasion, how it pairs]
Care & Durability: [Metal-specific care tips]
Customization: [Available in other sizes/metals — cross-sell naturally]
Our Commitment: [Brief trust statement unique to your store]
```

**Step 2 — Enrichment Checklist per Product:**
- [ ] Title rewritten with material + stone + product type formula
- [ ] Description rewritten (minimum 150 words, all unique)
- [ ] At minimum 1 additional image beyond supplier (detail shot, lifestyle, or worn)
- [ ] Alt text written (not from supplier)
- [ ] Certification info added if applicable (GIA cert number)
- [ ] Care instructions specific to metal/stone type
- [ ] Related products linked (matching set, warranty)

**Step 3 — Batch Rewriting Efficiency:**

For large catalogs, rewrite by category:
- Week 1: All engagement rings
- Week 2: All wedding bands
- Week 3: All diamond necklaces
- Etc.

Allocate approximately 20-30 minutes per product for quality rewrites.

---

## CAD/USD CURRENCY HANDLING

**Check CUR1 — Currency Display**
- PASS: Prices shown in CAD for Canadian visitors, USD for US visitors (if selling both)
- FAIL: All prices in USD only on .ca domain (customer confusion)

**Check CUR2 — Currency Schema**
- PASS: Schema uses correct currency code (CAD or USD) matching displayed price
- FAIL: Currency mismatch between schema and displayed price

**Check CUR3 — Exchange Rate Updates**
- PASS: If showing both CAD and USD, auto-updating exchange rate
- FAIL: Static exchange rate baked in (becomes wrong as rates fluctuate)

---

## MULTI-SUPPLIER CONSISTENCY

When using multiple suppliers (e.g., Stuller for fashion, RapNet for diamonds):

**Check MS1 — Consistent Product Data Format**
- PASS: All products follow same description format regardless of supplier source
- FAIL: Obvious supplier source visible from inconsistent descriptions

**Check MS2 — No Supplier Branding in Content**
- PASS: Supplier names not mentioned on customer-facing product pages
- FAIL: "Stuller item #XXX" visible in description or URL

---

## GENERATED FIX

### Bulk Content Rewrite Priority List

```markdown
## Supplier Content Fix Priority List

### Immediate Action Required (Over 50% duplicate):
Estimated products to rewrite: [X]
Estimated time at 20 min/product: [X] hours
Recommended approach: Hire content writer familiar with jewelry OR use AI-assisted writing with jeweler review

### Products to Prioritize First (Highest Traffic/Value):
1. Engagement rings — highest value, highest intent traffic
2. Diamond jewelry — certification content adds unique value
3. Wedding bands — seasonal peak importance
4. Custom pieces — naturally unique, minimal effort

### Tools That Can Help:
- ChatGPT/Claude: Generate initial draft from specs, then personalize
- Google Search Console: Identify which products currently get impressions (prioritize these)
- Screaming Frog: Bulk-identify pages with duplicate content flag
```

---

## SCORING

| Category | Weight |
|---|---|
| Description uniqueness | 40% |
| Data enrichment level | 30% |
| Image uniqueness | 20% |
| Price/inventory accuracy | 10% |

---

*JewelSEO v1.1.0 — jewelseo-suppliers sub-skill*
