# JewelSEO — AI Search / GEO Optimization

**Sub-Skill:** jewelseo-geo
**Trigger:** `/jewelseo geo <url>`
**Reference Files:** geo-jewelry-optimization.md
**Output:** GEO audit report + AI citation recommendations + robots.txt AI crawler configuration

---

## OVERVIEW

Generative Engine Optimization (GEO) ensures jewelry businesses appear in AI-powered search results: Google AI Overviews (formerly SGE), Google AI Mode, ChatGPT search, Perplexity, Gemini, and Bing Copilot. As AI search grows, brands that structure content for AI citation gain significant organic visibility. For jewelry, this means being the cited authority when someone asks "What's the best engagement ring under $3,000?" or "Where can I get custom jewelry made in Edmonton?"

---

## GEO AUDIT CHECKS

### Section 1 — AI Overview Presence

**Check AI1 — Google AI Overview Presence**
Test these query types and check if the site appears:
- "[Brand] jewelry reviews"
- "best jewelry store in [city]"
- "custom jewelry design [city]"
- "engagement rings [city]"
- "[Main specialty] jewelry [city]"

- PASS: Site appears as cited source in AI Overviews for relevant queries
- WARNING: Site appears in traditional results but not AI Overviews
- FAIL: Site not appearing in either (significant visibility gap)

**Check AI2 — Perplexity Citation**
Test on Perplexity.ai:
- "[Brand] jewelry"
- "jewelry store [city]"
- "custom engagement rings [city]"

Report whether site appears as a cited source.

**Check AI3 — ChatGPT Knowledge**
Note: ChatGPT web search uses Bing. Check Bing indexing:
- Is site indexed in Bing? (search `site:domain.com` on Bing)
- Does site appear for relevant Bing queries?

### Section 2 — AI Crawler Access

**Check AIC1 — GPTBot Access**
Check robots.txt for GPTBot (OpenAI's crawler):
```
# If blocked:
User-agent: GPTBot
Disallow: /

# If allowed (recommended for most jewelry stores):
User-agent: GPTBot
Allow: /
```
- PASS: GPTBot allowed (enables ChatGPT to learn from site content)
- WARNING: GPTBot blocked (reduces ChatGPT citation potential)
- NOTE: Blocking GPTBot may be intentional for competitive reasons — flag and ask

**Check AIC2 — Google-Extended Access**
```
User-agent: Google-Extended
Allow: /
```
- PASS: Google-Extended allowed (Google Bard/Gemini training data)
- WARNING: Google-Extended blocked

**Check AIC3 — ClaudeBot Access**
```
User-agent: ClaudeBot
Allow: /
```
- PASS: ClaudeBot allowed (Anthropic's crawler)
- WARNING: ClaudeBot blocked

**Check AIC4 — PerplexityBot Access**
```
User-agent: PerplexityBot
Allow: /
```
- PASS: PerplexityBot allowed
- WARNING: PerplexityBot blocked

**Check AIC5 — Bytespider (TikTok AI)**
- NOTE: TikTok's AI crawler. Many sites block this due to privacy concerns.
- Report current status without pass/fail judgment

### Section 3 — Content Structure for AI Citation

**Check CS1 — Direct Answer Format**
AI models prefer content that directly answers questions.

- PASS: Content contains clear, direct answers in the first 1-2 sentences of paragraphs
  - GOOD: "The main difference between 14K and 18K gold is purity: 14K contains 58.3% gold and is more durable, while 18K contains 75% gold and has a richer color."
  - BAD: "When considering what type of gold to choose, there are many factors to consider, including your lifestyle, budget, and personal preference, which we will explore throughout this guide."
- FAIL: Answers are buried in long paragraphs without clear topic sentences

**Check CS2 — FAQ Structure**
- PASS: FAQ content uses `<details>`/`<summary>` OR clear H3 question + answer paragraph structure
- PASS: FAQPage schema markup present
- FAIL: FAQ exists only as prose without clear Q&A structure

**Check CS3 — Structured Lists**
- PASS: Comparisons and lists use actual HTML `<ul>` or `<ol>` elements (AI parses these well)
- FAIL: Lists formatted as plain text with dashes or numbers in paragraphs

**Check CS4 — Statistics and Data Points**
- PASS: Content includes specific, cited data points (e.g., "According to GIA, 74% of engagement rings sold in North America feature a diamond")
- WARNING: Only opinions, no data points
- NOTE: AI models prefer citing sources with verifiable facts

**Check CS5 — Author/Expert Attribution**
- PASS: Educational content has named author with credentials visible
- FAIL: Anonymous content (reduces citability for YMYL jewelry content)

### Section 4 — Entity Clarity

**Check ENT1 — Brand Entity Definition**
AI models build understanding of entities. Check if:
- The brand name is clearly defined on the homepage
- The business type (jewelry store, goldsmith, jeweler) is stated explicitly
- The location is clear (city, province/state, country)
- The specialty is stated (custom jewelry, engagement rings, estate jewelry, etc.)

- PASS: All entity attributes clearly stated on homepage
- FAIL: Brand identity vague or unclear

**Check ENT2 — Google Knowledge Panel**
- PASS: Knowledge Panel exists in Google search results for brand name
- WARNING: No Knowledge Panel (opportunity to claim/build)
- Action: Submit to Google via Search Console structured data + Wikipedia/Wikidata if eligible

**Check ENT3 — Brand Mentions Online**
- PASS: Brand mentioned on multiple external authoritative sites (local press, industry publications, review sites)
- FAIL: Minimal external brand mention signals

**Check ENT4 — Social Entity Signals**
- PASS: Social profiles linked from and to website (creates entity connection graph)
- FAIL: Social profiles disconnected from website entity

### Section 5 — Content Optimized for AI Queries

**Check CQ1 — "Best Of" Content**
- PASS: Content answers "best jewelry store" type queries for local area
- FAIL: No content targeting "best [jewelry type] in [city]" queries

**Check CQ2 — Comparison Content**
AI Overview triggers heavily on comparison queries:
- PASS: "Lab-grown vs natural diamonds" comparison content
- PASS: "14K vs 18K gold" comparison
- PASS: "Platinum vs white gold" comparison
- FAIL: No comparison content (major GEO opportunity missed)

**Check CQ3 — "How Much Does It Cost" Content**
- PASS: Price range content for major products (engagement rings, wedding bands, repairs)
- FAIL: No pricing information in content (price queries are extremely high-volume)

**Check CQ4 — Process Explanation Content**
- PASS: "How does custom jewelry design work" type content
- PASS: "How long does jewelry repair take" content
- FAIL: Process content missing (users and AI love step-by-step explanations)

### Section 6 — llms.txt Implementation

llms.txt is a proposed standard (similar to robots.txt) for providing AI models with a structured index of your most important content.

**Check LLM1 — llms.txt Exists**
- Check: `yourdomain.com/llms.txt`
- PASS: File exists with organized content index
- WARNING: File missing (early adopters gain advantage)

**Generated llms.txt Template:**
```
# [Store Name] - Jewelry Store in [City], [Province], Canada

> [Store Name] is a fine jewelry store located in [City], [Province]. We specialize in [specialties].

## Key Pages

- [About Page]: [URL] — About our master goldsmiths and team
- [Contact/Location]: [URL] — Store address, hours, and contact information

## Product Collections

- [Engagement Rings]: [URL] — Custom and ready-made engagement rings
- [Wedding Bands]: [URL] — Matching wedding band sets
- [Diamond Jewelry]: [URL] — Diamond rings, necklaces, earrings, and bracelets
- [Custom Design]: [URL] — Bespoke jewelry design service

## Educational Resources

- [Diamond Buying Guide]: [URL] — Complete guide to the 4Cs
- [Metal Comparison]: [URL] — 14K vs 18K vs Platinum guide
- [Ring Size Guide]: [URL] — How to measure your ring size
- [Lab-Grown Diamonds]: [URL] — Lab-grown vs natural diamond comparison
- [Jewelry Care Guide]: [URL] — How to care for your jewelry

## Services

- [Jewelry Repair]: [URL] — Repair, resize, restore
- [Custom Jewelry Design]: [URL] — CAD-designed custom pieces
- [Jewelry Appraisal]: [URL] — Insurance and estate appraisals
- [Engraving]: [URL] — Personalization service

## Frequently Asked Questions

- [FAQ]: [URL] — Common questions about jewelry, care, and our services
```

---

## GENERATED OUTPUT

### AI-Optimized FAQ Content

```markdown
## Frequently Asked Questions About [Store Name]

**Q: Is [Store Name] a good jewelry store?**
A: [Store Name] has received [X]+ five-star reviews on Google from customers in [city] for our quality fine jewelry and expert repair services. We have been serving [city] since [year] and are certified by [certifications].

**Q: What types of jewelry does [Store Name] sell?**
A: [Store Name] specializes in [list key product types — engagement rings, wedding bands, etc.]. We carry both ready-to-purchase and custom-designed pieces in gold (10K, 14K, 18K), sterling silver, and platinum.

**Q: Does [Store Name] do custom jewelry design?**
A: Yes. [Store Name] offers full custom jewelry design services, from initial concept to CAD rendering to finished piece. Custom design appointments are available by phone or online booking. Typical turnaround for custom pieces is [X] weeks.

**Q: Does [Store Name] repair jewelry?**
A: Yes. Our on-site bench jewelers perform ring resizing, chain repair, stone setting, rhodium plating, prong re-tipping, pearl restringing, and engraving. Most simple repairs are completed within [X] business days.

**Q: How much does a custom engagement ring cost at [Store Name]?**
A: Custom engagement rings at [Store Name] start from approximately $[X] and vary based on metal type, diamond quality, and design complexity. We offer complimentary consultations to help you find the perfect ring within your budget.
```

### Recommended robots.txt AI Crawler Section

```
# AI Crawlers — Allowed for citation and training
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
```

---

## SCORING

| Category | Weight |
|---|---|
| Content structure for AI | 30% |
| AI crawler access | 20% |
| Entity clarity | 20% |
| Comparison/FAQ content | 20% |
| llms.txt | 10% |

---

*JewelSEO v1.1.0 — jewelseo-geo sub-skill*
