# JewelSEO — Trust, Security & Conversion SEO

**Sub-Skill:** jewelseo-trust
**Trigger:** `/jewelseo trust <url>`
**Reference Files:** eeat-jewelry-framework.md
**Output:** Trust audit report + trust score + improvement plan

---

## OVERVIEW

In luxury jewelry e-commerce, trust is the #1 conversion factor. Customers don't buy $2,000 rings from sites that feel sketchy. Google also rewards trust signals through E-E-A-T. This sub-skill audits every trust element that affects both user conversion and search engine perception.

---

## TRUST CHECKS

### Section 1 — Security & Technical Trust

**Check SEC1 — SSL Certificate**
- PASS: Valid SSL certificate, HTTPS throughout site, padlock visible in browser
- FAIL: Any HTTP pages, expired cert, or SSL errors

**Check SEC2 — PCI DSS Indicators**
- PASS: Site uses Shopify Payments, Stripe, or other PCI-compliant processor with visible security badge
- WARNING: Custom payment form without visible PCI compliance statement
- FAIL: No indication of secure payment processing

**Check SEC3 — Trust Badges on Checkout**
- PASS: SSL badge, accepted payment logos (Visa, MC, Amex, Interac), security seal visible near checkout
- FAIL: No trust badges at point of purchase (major conversion killer)

**Check SEC4 — Privacy Policy**
- PASS: Comprehensive privacy policy accessible from every page footer
- PASS (Canada): PIPEDA-compliant privacy policy (Canadian law requirement)
- FAIL: No privacy policy, or policy hidden

**Check SEC5 — Cookie Consent**
- PASS: Cookie consent banner/notice for GDPR/PIPEDA compliance (if tracking cookies used)
- FAIL: Tracking cookies used without consent mechanism (legal risk)

### Section 2 — Certification & Credential Trust

**Check CERT1 — GIA/IGI/AGS Certification Logos**
- PASS: Certification logos prominently displayed with link to verification
- WARNING: Mentioned in text without visual badge
- FAIL: No certification information (critical for diamond sales)

**Check CERT2 — Industry Association Membership**
- PASS: Canadian Jewellers Association (CJA), Jewellers of America (JA), or similar association badge displayed
- FAIL: Association member but not displaying badge

**Check CERT3 — BBB Accreditation**
- PASS: BBB accreditation badge linked to live BBB profile
- WARNING: BBB profile exists but not displayed on site
- FAIL: No BBB presence (important trust signal especially for older demographic)

**Check CERT4 — Jeweler's Credentials**
- PASS: GIA Graduate Gemologist, Master Goldsmith, AGS credentials clearly stated with name
- WARNING: "GIA certified" mentioned but not which specific credential or who holds it
- FAIL: No individual credentials mentioned

**Check CERT5 — Years in Business**
- PASS: Years in business prominently stated ("Serving Edmonton since 1987")
- FAIL: No mention of business longevity

### Section 3 — Policy Transparency

**Check POL1 — Return/Refund Policy**
- PASS: Clear return policy on product pages AND dedicated policy page
- PASS: For custom jewelry: clear explanation of made-to-order non-return policy with alternatives
- FAIL: No return policy visible on product pages

**Check POL2 — Return Policy Terms**
- PASS: Specific timeframe (30 days), condition requirements, process clearly stated
- FAIL: Vague policy ("We accept returns based on our discretion")

**Check POL3 — Shipping Policy**
- PASS: Shipping timelines, carriers used, insurance on shipped jewelry, free shipping threshold stated
- FAIL: No shipping policy information

**Check POL4 — Warranty/Guarantee**
- PASS: Lifetime warranty, manufacturer warranty, or service guarantee clearly stated
- PASS: Specific terms: what's covered, what's not, how to claim
- FAIL: No warranty information (MAJOR missed trust opportunity for jewelry)

**Check POL5 — Sizing & Exchanges**
- PASS: Free ring sizing/exchange policy clearly stated (removes purchase hesitation)
- FAIL: No sizing policy (customers afraid to buy online without knowing resize options)

**Check POL6 — Custom Order Terms**
- PASS (for custom jewelers): Custom order deposit requirements, timeline, revision process, cancellation policy clearly explained
- FAIL: Custom order process vague or missing (leads to disputes)

### Section 4 — Contact & Transparency

**Check CON1 — Physical Address Visible**
- PASS: Full street address in footer AND on dedicated contact page
- FAIL: No physical address (huge red flag for jewelers — where are you?)

**Check CON2 — Phone Number Visible**
- PASS: Phone number in header or top of every page (click-to-call on mobile)
- FAIL: Phone number only in footer or buried in contact page

**Check CON3 — Email Address**
- PASS: Direct email address (not just contact form)
- WARNING: Contact form only (some customers refuse to use forms)

**Check CON4 — Live Chat**
- PASS: Live chat available during business hours
- WARNING: Chatbot only, no human backup

**Check CON5 — Response Time**
- PASS: Response time prominently stated ("We reply within 2 business hours")
- WARNING: No response time expectation set

### Section 5 — Social Proof

**Check SP1 — Customer Reviews Prominent**
- PASS: Average rating and review count visible on homepage and product pages
- FAIL: Reviews exist but buried or hidden

**Check SP2 — Review Authenticity Signals**
- PASS: Reviews include customer names, photos, specific product details
- FAIL: Anonymous reviews or "J.D., Edmonton" only (looks fake)

**Check SP3 — Testimonials With Photos**
- PASS: Named testimonials with customer photos and/or product photos (with permission)
- WARNING: Text-only testimonials

**Check SP4 — Social Media Following**
- PASS: Social follower counts visible and substantial (1,000+ followers)
- WARNING: Low follower counts can hurt trust

**Check SP5 — Press/Media Mentions**
- PASS: Press mentions, awards, or media features highlighted ("As seen in Edmonton Journal")
- WARNING: Missing (opportunity to mention any press coverage)

**Check SP6 — User-Generated Content**
- PASS: Customer photos (Instagram feed, tagged photos) displayed on site
- WARNING: No UGC integration

### Section 6 — Ethical & Sustainability Trust

**Check ETH1 — Conflict-Free Diamond Statement**
- PASS: Conflict-free/Kimberley Process compliance statement (especially for diamond stores)
- FAIL: No sustainability/sourcing statement (growing customer expectation, especially Gen Z/Millennial buyers)

**Check ETH2 — Lab-Grown Transparency**
- PASS: Clear distinction between lab-grown and natural in all product listings (FTC requirement)
- FAIL: Ambiguous labeling that could mislead buyers

**Check ETH3 — Recycled Metal Options**
- PASS: Recycled gold/platinum option available and mentioned
- WARNING: Not offered (missed sustainability marketing opportunity)

**Check ETH4 — Ethical Gemstone Sourcing**
- PASS: Sourcing information for colored stones (Canadian diamonds, Fair Trade gems)
- WARNING: No sourcing transparency

### Section 7 — Financial Trust

**Check FIN1 — Financing Options Displayed**
- PASS: Financing options (Affirm, Klarna, PayBright, financing through jeweler) displayed on product pages
- WARNING: Financing available but not promoted (reduces conversions on high-ticket items)
- FAIL: No financing options for $1,000+ items (significant conversion barrier)

**Check FIN2 — Price Transparency**
- PASS: Prices clearly displayed on all items
- FAIL: "Call for price" on most items (creates friction and loses online shoppers)

**Check FIN3 — Accepted Payment Methods**
- PASS: Payment method icons clearly displayed (Visa, MC, Amex, Interac Debit for Canada)
- WARNING: Payment methods not displayed until checkout

**Check FIN4 — Insurance Information**
- PASS: Information about jewelry insurance and appraisals available (shows care for customer's long-term investment)
- WARNING: No insurance information

---

## TRUST SCORE CALCULATION

```
Trust Score =
  (Security & Technical: 20%) +
  (Certifications & Credentials: 25%) +
  (Policy Transparency: 20%) +
  (Contact & Accessibility: 15%) +
  (Social Proof: 10%) +
  (Ethical & Sustainability: 5%) +
  (Financial Trust: 5%)
```

---

## GENERATED OUTPUT

### Trust Score Card

```
╔══════════════════════════════════════════╗
║  💎 JewelSEO Trust Audit — [Site Name]  ║
╠══════════════════════════════════════════╣
║  Overall Trust Score: [XX]/100          ║
╠══════════════════════════════════════════╣
║  🔴 Critical Trust Issues:              ║
║  [List critical issues]                 ║
╠══════════════════════════════════════════╣
║  🟢 Strong Trust Signals:               ║
║  [List what's working]                  ║
╚══════════════════════════════════════════╝
```

### Trust Improvement Priority Plan

| Priority | Trust Issue | Revenue Impact | Fix Time |
|---|---|---|---|
| 1 | Missing SSL | 🔴 Critical | 1 hour |
| 2 | No return policy on product pages | 🟠 High | 2 hours |
| 3 | No GIA/certification badge | 🟠 High | 30 min |
| 4 | No financing options | 🟡 Medium | 1 day |
| 5 | No conflict-free statement | 🟡 Medium | 2 hours |

---

*JewelSEO v1.1.0 — jewelseo-trust sub-skill*
