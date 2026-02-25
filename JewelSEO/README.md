# 💎 JewelSEO

**The World's Most Advanced Jewelry SEO Skill for Claude Code**

> *"From the bench to the browser — SEO that understands the craft."*
> Built by a Bench Jeweler with 8+ years of experience who understands both the craft and the code.

---

![Version](https://img.shields.io/badge/version-1.1.0-blue)
![License](https://img.shields.io/badge/license-MIT-green)
![Platform](https://img.shields.io/badge/platform-Claude%20Code-purple)
![Jewelry](https://img.shields.io/badge/built%20for-Jewelry%20Stores%20Worldwide-gold)
![Canada](https://img.shields.io/badge/🇨🇦-Made%20in%20Canada-red)

---

## What is JewelSEO?

JewelSEO is a comprehensive, jewelry-specific SEO audit and optimization skill for [Claude Code](https://github.com/anthropics/claude-code). It works for **any jewelry store, on any platform, anywhere in the world** — with bonus features for Canadian stores and Shopify users.

Unlike generic SEO tools, JewelSEO understands:

- The difference between **14K and 18K** and why it matters for product descriptions
- That **GIA certification** is a trust signal, not just metadata
- Why **Shopify's dual URL structure** creates duplicate content for jewelry stores
- Why **supplier feed descriptions** (Stuller, RapNet, Polygon) are a duplicate content trap
- The **seasonal rhythm** of jewelry sales (Valentine's > Mother's Day > Christmas)
- Why **product images need to be 1000×1000px minimum** for jewelry zoom
- How **lab-grown diamond content** is the fastest-growing SEO opportunity in jewelry
- That **Canadian jewelers** need AODA compliance and bilingual considerations (EN/FR)

---

## Features

### 19 Specialized Sub-Skills
Each sub-skill is a deep-domain expert:

| Command | What It Does |
|---|---|
| `/jewelseo audit` | Full parallel audit with up to 11 agents |
| `/jewelseo product` | Deep product page analysis |
| `/jewelseo schema` | Schema audit + jewelry-specific JSON-LD generation |
| `/jewelseo images` | Image optimization + alt text generation |
| `/jewelseo shopify` | Shopify-specific SEO (canonical, duplicate content, Liquid fixes) |
| `/jewelseo local` | Local SEO + GBP optimization for physical stores |
| `/jewelseo content` | Content & E-E-A-T analysis (jewelry-specific framework) |
| `/jewelseo technical` | Technical SEO + Core Web Vitals |
| `/jewelseo geo` | AI Overviews / GEO optimization (ChatGPT, Perplexity, Gemini) |
| `/jewelseo competitor` | Competitor analysis + keyword/content gap matrix |
| `/jewelseo sitemap` | Sitemap analysis + image sitemap generation |
| `/jewelseo trust` | Trust signals, SSL, certifications, policies |
| `/jewelseo social` | OG tags, Pinterest Rich Pins, Video SEO |
| `/jewelseo plan` | 30/60/90-day strategy + content calendar |
| `/jewelseo suppliers` | Supplier feed duplicate content detection + fix |
| `/jewelseo accessibility` | WCAG 2.1 AA + AODA compliance audit |
| `/jewelseo backlinks` | Backlink profile + link building opportunities |
| `/jewelseo international` | hreflang + bilingual SEO (English/French for Canada) |
| `/jewelseo visual` | Visual screenshot analysis via Playwright (5 viewports) |
| `/jewelseo quick` | 2-minute summary of top 5 critical issues |
| `/jewelseo compare` | Head-to-head comparison of two jewelry sites |

### Up to 11 Parallel Subagents
Full audits spawn up to 11 specialized agents simultaneously (10 core + 1 visual if Playwright installed).

### 21 Reference Files
Real jewelry industry data loaded on-demand (RAG pattern):
- Diamond 4Cs grading standards
- Metal purity and hallmark reference
- Gemstone types, treatments, certifications
- Canadian jewelry SEO specifics
- Shopify Liquid code fixes
- WCAG 2.1 AA jewelry checklist
- Jewelry keyword database
- Seasonal content calendar
- ...and more

### 12 Store Type Templates
Optimized for:
- Fine Jewelry
- Bridal/Engagement
- Custom/Bespoke
- Fashion/Costume
- Estate/Vintage
- Lab-Grown Diamond
- Jewelry Repair
- Watch + Jewelry
- Wholesale
- Online-Only
- Multi-Location
- Canadian Jewelry Stores

---

## Installation

### Windows (PowerShell)

```powershell
# Navigate to JewelSEO folder
cd "C:\Users\YourName\Desktop\JewelSEO"

# Run installer
.\install.ps1
```

### macOS / Linux (bash)

```bash
# Navigate to JewelSEO folder
cd ~/Desktop/JewelSEO

# Make executable and run
chmod +x install.sh
./install.sh
```

### Manual Installation

Copy folders to Claude Code's skills directory:

**Windows:** `C:\Users\[Username]\.claude\skills\`
**macOS/Linux:** `~/.claude/skills/`

Copy agents:

**Windows:** `C:\Users\[Username]\.claude\agents\`
**macOS/Linux:** `~/.claude/agents/`

---

## Quick Start

```
/jewelseo help
```

Run your first audit:
```
/jewelseo audit https://yourjewelrystore.com
```

Quick check (2 minutes):
```
/jewelseo quick https://yourjewelrystore.com
```

Product page deep dive:
```
/jewelseo product https://yourstore.com/products/14k-gold-diamond-ring
```

Generate ready-to-use schema:
```
/jewelseo schema https://yourjewelrystore.com
```

---

## Output Examples

### Jewelry SEO Health Score

```
╔══════════════════════════════════════════════╗
║  💎 JewelSEO Full Audit — mystore.ca        ║
║  Store Type: Custom/Bespoke | Platform: Shopify ║
╠══════════════════════════════════════════════╣
║  Overall Score: 73/100 (C+)                 ║
║  ████████████████████░░░░░░░░░░ 73%         ║
╠══════════════════════════════════════════════╣
║  Product Pages & Schema   62/100  🟡        ║
║  Technical SEO            81/100  🟢        ║
║  Content & E-E-A-T        68/100  🟡        ║
║  Image Optimization       55/100  🟠        ║
║  Local SEO                88/100  🟢        ║
║  AI/GEO Visibility        45/100  🔴        ║
║  Trust & Security         79/100  🟢        ║
╚══════════════════════════════════════════════╝
```

### Generated Product Schema
Complete jewelry-specific JSON-LD with material, karat, stone specifications, certifications, shipping, and return policy — ready to copy-paste.

### Action Plan
Prioritized fixes with estimated traffic impact, implementation difficulty, and copy-paste code solutions.

---

## Architecture

```
JewelSEO/
├── jewelseo/                    ← Main orchestrator
│   ├── SKILL.md                 ← Routes all 23 commands
│   └── references/              ← 21 jewelry data files (RAG)
│
├── jewelseo-[sub-skill]/        ← 19 specialized sub-skills
│   └── SKILL.md                 ← Deep domain expertise
│
├── jewelseo-plan/
│   ├── SKILL.md
│   └── assets/                  ← 12 store type templates
│
├── agents/                      ← 11 parallel subagents
│   └── jewelseo-*.md
│
├── scripts/                     ← Python scripts (v1.1)
│   ├── capture_screenshots.py   ← Playwright screenshot capture
│   └── analyze_visual.py        ← Color, contrast, CLS analysis
│
├── docs/                        ← Documentation
├── requirements.txt             ← Python deps (Playwright, Pillow, numpy)
│
├── install.ps1                  ← Windows installer
├── install.sh                   ← Unix/macOS installer
├── uninstall.ps1
└── uninstall.sh
```

---

## vs. Generic SEO Tools

| Feature | Generic SEO Tools | JewelSEO |
|---|---|---|
| Jewelry-specific schema (karat, stone, cert) | ❌ | ✅ |
| Shopify dual URL duplicate content detection | ❌ | ✅ |
| Canadian AODA compliance | ❌ | ✅ |
| Supplier feed duplicate content audit | ❌ | ✅ |
| Jewelry seasonal content calendar | ❌ | ✅ |
| GIA/IGI certification schema | ❌ | ✅ |
| Lab-grown vs natural content strategy | ❌ | ✅ |
| Bilingual EN/FR analysis | ❌ | ✅ |
| Jewelry image standards (1000px zoom requirement) | ❌ | ✅ |
| Jewelry-specific E-E-A-T framework | ❌ | ✅ |
| GBP optimization for jewelry stores | ❌ | ✅ |
| Jewelry keyword database | ❌ | ✅ |
| Platform auto-detection | ❌ | ✅ |
| Real browser screenshots (Playwright) | ❌ | ✅ |
| Up to 11 parallel agents | ❌ | ✅ |

---

## Scoring System

| Score | Grade | Meaning |
|---|---|---|
| 90–100 | A+ / A | Jewelry SEO Excellence — Industry Leader |
| 80–89 | B+ / B | Strong — Minor optimizations needed |
| 70–79 | C+ / C | Average — Significant room for improvement |
| 60–69 | D+ / D | Below Average — Major issues need attention |
| Below 60 | F | Critical — Immediate action required |

**Severity Colors:**
- 🔴 Critical — Fix immediately
- 🟠 High — Fix this week
- 🟡 Warning — Fix this month
- 🟢 Good — Working well
- ⭐ Excellent — Best-in-class implementation

---

## Works Worldwide — Built in Canada

JewelSEO supports **any jewelry store, anywhere**. All platforms (Shopify, WooCommerce, BigCommerce, Magento, Squarespace, Wix, Custom) and all store types (fine, bridal, custom, fashion, estate, lab-grown, repair, wholesale, and more).

Canadian stores also get extra built-in features:
- **AODA** (Accessibility for Ontarians with Disabilities Act) compliance checks
- **PIPEDA** privacy policy requirements
- **Bilingual (EN/FR)** content and hreflang analysis
- **Canadian Jewellers Association** (CJA) as trust signal
- **CAD currency** in schema templates (USD/EUR/GBP also supported)
- **Interac** as payment method trust signal
- **Canadian holiday** content calendar (Thanksgiving in October!)
- **Edmonton/Alberta-specific** local SEO signals

---

## Author

Built with ❤️ by **Pulpo** (Rochdi), Edmonton, Alberta, Canada.

A bench jeweler with 8+ years of hands-on experience who got tired of generic SEO tools that don't understand the difference between a pavé setting and a princess cut.

---

## License

MIT — Free to use, modify, and distribute. See [LICENSE](LICENSE).

---

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md) for how to contribute jewelry data, SEO guidance, or platform-specific improvements.

---

*"The craft deserves better tools."*
