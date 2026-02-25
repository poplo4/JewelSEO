# GEO (Generative Engine Optimization) for Jewelry

**Used by:** jewelseo-geo
**Purpose:** AI search optimization strategies specific to jewelry businesses

---

## AI Search Platforms Relevant to Jewelry (2025–2026)

| Platform | AI Tool | Market Share (US/Canada) | Jewelry Query Volume |
|---|---|---|---|
| Google | AI Overviews + AI Mode | 80–90% | Very High |
| Bing | Copilot / Bing AI | 5–10% | Medium |
| OpenAI | ChatGPT (web search) | Growing | Medium |
| Perplexity | Perplexity AI | Growing | Medium |
| Google | Gemini (standalone) | Growing | Medium |
| Apple | Apple Intelligence | Growing | Emerging |

---

## Query Types Where Jewelry Brands Can Appear in AI Results

### Local Intent Queries (High Priority for Physical Stores)
- "best jewelry store in Edmonton"
- "custom engagement ring designer near me"
- "where to get jewelry repaired in [city]"
- "jewelry store open Sunday [city]"

**AI Optimization Strategy:**
- Ensure strong Google Business Profile (Google pulls from GBP for local AI results)
- Consistent NAP in LocalBusiness schema
- Review quantity and quality (AI cites highly-reviewed local businesses)

### Educational/Research Queries (High Priority for All Stores)
- "what is the best diamond cut for an engagement ring"
- "difference between lab grown and natural diamonds"
- "how to choose a diamond"
- "what does carat mean in jewelry"
- "which is better 14k or 18k gold"

**AI Optimization Strategy:**
- Create comprehensive, accurate answer-first content
- Structure with clear H2/H3 headings and bullet lists
- Include specific data points and statistics
- Add FAQPage schema

### Comparison Queries (Growing Trend)
- "lab diamond vs moissanite"
- "white gold vs platinum"
- "GIA vs IGI certification"
- "Blue Nile vs local jeweler"
- "Brilliant Earth vs independent jeweler"

**AI Optimization Strategy:**
- Create honest, balanced comparison content
- Use structured comparison tables
- Be transparent about your perspective (local, independent, expert)

### How-To Queries (AI Loves Step-by-Step)
- "how to propose with a ring"
- "how to measure ring size at home"
- "how to clean gold jewelry"
- "how to tell if a diamond is real"

**AI Optimization Strategy:**
- Use HowTo schema
- Number steps clearly (AI parses numbered steps well)
- Keep each step concise (1–2 sentences ideal)

---

## Content Formatting for AI Citation

### Principle 1: Answer First
Put the direct answer in the first sentence. AI models extract and cite the clearest answer.

**Weak:**
> "When thinking about which karat of gold to choose for your engagement ring, there are many factors you'll want to consider, including your lifestyle, budget preferences, and aesthetic goals..."

**Strong:**
> "14K gold is recommended for most engagement rings because it contains 58.3% pure gold and offers the best combination of durability, affordability, and beauty for everyday wear."

### Principle 2: Use Lists
AI models parse structured lists better than embedded prose.

**Weak:**
> "The 4Cs of diamonds are cut, color, clarity, and carat weight, and they all affect the price and appearance of a diamond in different ways."

**Strong:**
> "The 4Cs of diamond quality are:
> - **Cut:** The most important factor — determines brilliance and fire
> - **Color:** Graded D (colorless) to Z (light yellow); G–H is ideal value
> - **Clarity:** From FL (flawless) to I3; VS2–SI1 is the sweet spot
> - **Carat:** Weight, not size; 1ct = 0.2 grams"

### Principle 3: Use Tables for Comparisons
AI models cite table data when answering comparison queries.

### Principle 4: Cite Sources Within Content
When making factual claims, reference authoritative sources:
- "According to GIA..."
- "The Gemological Institute of America defines..."
- "The Canadian Jewellers Association recommends..."

### Principle 5: Keep Paragraphs Short
AI models extract 2–3 sentence passages. Long paragraphs dilute the "citable" information.

---

## AI Crawler Access Recommendations

For most jewelry stores, ALLOW all major AI crawlers:

```
# Recommended for jewelry stores wanting AI visibility
User-agent: GPTBot
Allow: /

User-agent: Google-Extended
Allow: /

User-agent: ClaudeBot
Allow: /

User-agent: PerplexityBot
Allow: /

User-agent: cohere-ai
Allow: /

User-agent: anthropic-ai
Allow: /
```

**Exceptions — when to BLOCK:**
- If worried about competitor AI training on your unique content/pricing
- If you have proprietary design portfolios you don't want scraped
- Legal advice from your lawyer (some industries have restrictions)

---

## llms.txt Standard

llms.txt (proposed standard, gaining adoption 2025–2026) helps AI models understand your site:

Location: `yourdomain.com/llms.txt`

**Full Template for Jewelry Store:**
```
# [Store Name]

> [Store Name] is a [description] jewelry store located in [City], [Province], Canada.
> We specialize in [specialties]. Established [year].

## Essential Pages

- [Store Name Home]: [URL]
- About [Store Name]: [URL]
- Contact & Location: [URL]
- [Store Name] Reviews: [URL]

## Collections & Products

- Engagement Rings: [URL]
- Wedding Bands: [URL]
- Diamond Jewelry: [URL]
- [Main collection]: [URL]
- Custom Jewelry Design: [URL]

## Educational Resources

- Diamond Buying Guide: [URL]
- Lab-Grown vs Natural Diamonds: [URL]
- Metal Comparison Guide (14K vs 18K vs Platinum): [URL]
- Ring Size Guide: [URL]
- Jewelry Care Guide: [URL]
- Gemstone Education: [URL]

## Services

- Jewelry Repair: [URL]
- Custom Design Process: [URL]
- Jewelry Appraisal: [URL]
- Engraving & Personalization: [URL]

## Blog / Articles

- [Recent Post 1]: [URL]
- [Recent Post 2]: [URL]

## Frequently Asked Questions

- FAQ: [URL]

## Contact

Phone: [Phone]
Email: [Email]
Address: [Address]
Hours: [Hours]
```

---

*JewelSEO v1.1.0 — reference file*
