# Supplier Feed SEO Guide for Jewelry Stores

**Used by:** jewelseo-suppliers
**Purpose:** How to turn supplier product data into SEO-friendly unique content

---

## The Duplicate Content Problem

When you use Stuller, RapNet, or other supplier feeds verbatim:
- Your product description is identical to potentially 100s of other retailers
- Google identifies this as duplicate content
- Google filters duplicate pages from results (shows only the "best" version)
- Your store likely isn't the "best" version (Stuller's own site or larger retailers win)
- Result: Your pages aren't indexed or rank page 5+

**Scale of the problem:**
- 500 products with duplicate descriptions = ~500 pages of thin/duplicate content
- Google may penalize the entire domain for low-quality content at scale
- Google Search Console may show impressions but 0 clicks (filtered from results)

---

## Common Jewelry Supplier Feed Sources

| Supplier | Feed Type | SEO Risk |
|---|---|---|
| Stuller | Automated catalog sync | Very High — widely distributed to many retailers |
| RapNet / IDEX | Diamond data feeds | High — same 4Cs data on many sites |
| Polygon | General jewelry catalog | High |
| EDGE Retail Academy POS | POS catalog | Medium — depends on template use |
| Swarovski B2B | Crystal components | High |
| Rio Grande | Findings/components | Medium |
| Jeweler's Mutual (insurance) | N/A | — |

---

## Content Differentiation Strategy

### Level 1 — Minimum Viable Differentiation (20 min/product)
Suitable when speed is priority:
1. Rewrite first paragraph completely (rest can be lightly edited)
2. Add care instructions specific to metal/stone combination
3. Add your expertise angle ("As a GIA Graduate Gemologist, I recommend...")
4. Add availability/customization note ("Available in 14K or 18K on request")

### Level 2 — Strong SEO Differentiation (30-45 min/product)
Recommended for high-value items:
1. Completely rewrite product description (use supplier data for specs only)
2. Lead with emotional/occasion angle
3. Include all technical specifications in unique prose
4. Add care guide specific to metal and stone
5. Include customization options
6. Add expert commentary on quality

### Level 3 — Premium Differentiation (1-2 hours/product)
For hero/flagship products:
1. Complete unique description
2. Photography: your own photos or lifestyle shots
3. Video walkthrough or 360° view
4. Customer review highlighted
5. Related products handpicked (not algorithmic)

---

## AI-Assisted Content Workflow

For high-volume rewriting:

1. **Gather supplier data:** metal type, karat, stone type, carat, cut, color, clarity, dimensions, price
2. **Run this prompt** in Claude/ChatGPT:

```
You are an expert jewelry copywriter for [Store Name], a fine jewelry store in Edmonton, Alberta, Canada.
Our master goldsmith has 8 years of bench experience.

Write a unique, compelling product description for:
- Product: [Type]
- Metal: [Karat] [Color] Gold
- Stone: [Carat] [Cut] [Stone] [Color Grade] [Clarity Grade]
- Certificate: [Cert body #Number] (if applicable)
- Setting: [Style]
- Available sizes: [Range]

Requirements:
- 200-250 words
- Lead with emotional/occasion angle
- Include all specifications naturally in prose
- End with care instructions specific to this metal/stone
- Include a mention of customization options
- Tone: expert but warm and approachable
- Do NOT use: "beautiful," "stunning," "gorgeous," "perfect" (overused)
- DO use: specific craftsmanship details, material properties, care notes
```

3. **Review and personalize** — Add your voice, correct any errors, add local context
4. **Upload unique description** to store

---

## Description Length by Product Value

| Price Range | Recommended Length | Justification |
|---|---|---|
| Under $200 | 100–150 words | Purchase is lower risk; brief is fine |
| $200–$500 | 150–250 words | Some research needed; moderate depth |
| $500–$1,500 | 250–350 words | Considered purchase; needs confidence-building |
| $1,500–$5,000 | 350–500 words | High investment; thorough description critical |
| Over $5,000 | 500+ words | Maximum trust-building and detail needed |

---

## Metadata for Supplier Products

Even if bulk-importing supplier data, ensure these are NEVER duplicated:

| Field | Fix |
|---|---|
| SEO title | Always custom: "[Stone] [Karat] [Metal] [Type] — [Store]" |
| Meta description | Always unique: 150-160 chars, compelling |
| URL slug/handle | Never use supplier part numbers |
| Image alt text | Always descriptive, never supplier image file names |

---

## Maintaining Uniqueness at Scale

For catalogs of 500+ products:
1. Create 10–15 description templates by product category
2. Fill in variable fields (metal, stone, measurements) from supplier data
3. Ensure no two products share the exact same template version
4. Rotate 3–5 opening hooks per category to prevent similarity patterns

---

*JewelSEO v1.1.0 — reference file*
