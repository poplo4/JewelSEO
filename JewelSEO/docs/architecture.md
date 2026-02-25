# JewelSEO Architecture

> How JewelSEO is built and why it works the way it does.

---

## Overview

JewelSEO is a Claude Code **skill** — a structured prompt system that gives Claude specialized domain knowledge and a consistent workflow for jewelry SEO audits.

```
User types:  /jewelseo audit https://mystore.ca
                    ↓
         jewelseo/SKILL.md (orchestrator)
                    ↓
         Auto-detects store type + platform
                    ↓
         Routes to jewelseo-audit/SKILL.md
                    ↓
         Spawns up to 11 parallel subagents
                    ↓
         Aggregates results → 4-5 output files
```

---

## Directory Structure

```
JewelSEO/
├── jewelseo/                        ← Main orchestrator skill
│   ├── SKILL.md                     ← Routes all /jewelseo commands
│   └── references/                  ← 21 reference files (RAG)
│       ├── diamond-4cs-reference.md
│       ├── metal-purity-reference.md
│       ├── jewelry-seo-keywords.md
│       ├── jewelry-visual-standards.md
│       └── ... (17 more)
│
├── jewelseo-audit/SKILL.md          ← Full parallel audit
├── jewelseo-product/SKILL.md        ← Product page analysis
├── jewelseo-schema/SKILL.md         ← Schema markup
├── jewelseo-images/SKILL.md         ← Image optimization
├── jewelseo-shopify/SKILL.md        ← Shopify-specific SEO
├── jewelseo-local/SKILL.md          ← Local SEO + GBP
├── jewelseo-content/SKILL.md        ← Content + E-E-A-T
├── jewelseo-technical/SKILL.md      ← Technical SEO + CWV
├── jewelseo-geo/SKILL.md            ← AI/GEO optimization
├── jewelseo-competitor/SKILL.md     ← Competitor analysis
├── jewelseo-sitemap/SKILL.md        ← Sitemap analysis
├── jewelseo-trust/SKILL.md          ← Trust signals
├── jewelseo-social/SKILL.md         ← Social/OG/Pinterest
├── jewelseo-plan/                   ← Strategy planning
│   ├── SKILL.md
│   └── assets/                      ← 12 store templates
│       ├── fine-jewelry-template.md
│       ├── bridal-specialist-template.md
│       └── ... (10 more)
├── jewelseo-suppliers/SKILL.md      ← Supplier feed SEO
├── jewelseo-accessibility/SKILL.md  ← WCAG/AODA
├── jewelseo-backlinks/SKILL.md      ← Backlink analysis
├── jewelseo-international/SKILL.md  ← hreflang + bilingual
├── jewelseo-visual/SKILL.md         ← Visual screenshot analysis (v1.1)
│
├── agents/                          ← 11 parallel subagents
│   ├── jewelseo-technical.md
│   ├── jewelseo-content.md
│   ├── jewelseo-schema.md
│   ├── jewelseo-images.md
│   ├── jewelseo-platform.md
│   ├── jewelseo-local.md
│   ├── jewelseo-trust.md
│   ├── jewelseo-geo.md
│   ├── jewelseo-accessibility.md
│   ├── jewelseo-backlinks.md
│   └── jewelseo-visual.md           ← (v1.1)
│
├── scripts/                         ← Python scripts (v1.1)
│   ├── capture_screenshots.py
│   └── analyze_visual.py
│
├── docs/                            ← Documentation
├── requirements.txt                 ← Python deps (Playwright, Pillow, numpy)
├── install.ps1 / install.sh
└── uninstall.ps1 / uninstall.sh
```

---

## Core Design Patterns

### 1. Skill Routing (Orchestrator Pattern)

The main `jewelseo/SKILL.md` file is the single entry point. It:

1. Parses the command (e.g., `audit`, `product`, `schema`)
2. Detects the store type and platform automatically
3. Loads relevant reference files
4. Delegates to the appropriate sub-skill

This means users only need to remember one command: `/jewelseo`.

### 2. RAG — Reference Files Loaded On-Demand

The 21 reference files in `jewelseo/references/` are **not** loaded into every prompt. They are loaded selectively based on what the sub-skill needs:

| Sub-skill | Reference Files Loaded |
|---|---|
| `jewelseo-product` | diamond-4cs, metal-purity, jewelry-schema-types |
| `jewelseo-technical` | cwv-thresholds, shopify-seo-checklist |
| `jewelseo-local` | local-seo-checklist, canadian-jewelry-seo |
| `jewelseo-content` | eeat-framework, jewelry-keywords, seasons-calendar |
| `jewelseo-schema` | jewelry-schema-types, google-merchant-center |

This keeps prompts focused and prevents context bloat.

### 3. Parallel Subagents (Full Audit)

When `/jewelseo audit` runs, it spawns up to 11 specialized agents simultaneously using Claude Code's Task tool:

```
jewelseo-audit
    ├── → jewelseo-technical agent    (CWV, HTTPS, crawlability)
    ├── → jewelseo-content agent      (E-E-A-T, content gaps)
    ├── → jewelseo-schema agent       (structured data)
    ├── → jewelseo-images agent       (alt text, dimensions)
    ├── → jewelseo-platform agent     (Shopify/WooCommerce checks)
    ├── → jewelseo-local agent        (GBP, NAP, citations)
    ├── → jewelseo-trust agent        (SSL, policies, reviews)
    ├── → jewelseo-geo agent          (AI Overviews, llms.txt)
    ├── → jewelseo-accessibility agent (WCAG, AODA)
    ├── → jewelseo-backlinks agent    (domain authority, links)
    └── → jewelseo-visual agent       (screenshots, visual UX — skips if no Playwright)
```

Each agent returns a structured JSON object with score, grade, issues, and recommendations. The orchestrator aggregates these into the final weighted score.

### 4. Auto-Detection System

JewelSEO auto-detects store type and platform on every run.

**Store type detection** (from homepage content, product titles, meta descriptions):

| Store Type | Detection Signals |
|---|---|
| Fine Jewelry | "18K", "platinum", "diamond", "GIA", price > $1000 |
| Bridal | "engagement ring", "wedding band", "proposal" |
| Custom/Bespoke | "custom", "bespoke", "design your own", "CAD" |
| Fashion/Costume | "gold-plated", "fashion jewelry", price < $100 |
| Estate/Vintage | "estate", "vintage", "antique", "pre-owned" |
| Lab-Grown Diamond | "lab-grown", "lab-created", "CVD", "HPHT" |
| Jewelry Repair | "repair", "resize", "engraving", "restoration" |
| Watch + Jewelry | "watch", "timepiece", "movement", "chronograph" |
| Wholesale | "wholesale", "trade", "minimum order", "reseller" |

**Platform detection** (from HTML source):

| Platform | Detection Signal |
|---|---|
| Shopify | `cdn.shopify.com`, `Shopify.theme`, `/collections/` |
| WooCommerce | `wp-content/plugins/woocommerce` |
| BigCommerce | `cdn11.bigcommerce.com` |
| Magento | `mage/`, `Magento_Ui` |
| Squarespace | `squarespace.com/universal` |
| Wix | `static.wixstatic.com` |

### 5. Weighted Scoring System

The Jewelry SEO Health Score is a weighted composite:

| Category | Weight | Sub-skill |
|---|---|---|
| Product Pages & Schema | 16% | product + schema |
| Technical SEO | 14% | technical |
| Content & E-E-A-T | 13% | content |
| Image Optimization | 11% | images |
| Visual Design & UX | 8% | visual (Playwright) |
| Local SEO | 9% | local |
| AI/GEO Visibility | 7% | geo |
| Trust & Security | 7% | trust |
| Accessibility | 5% | accessibility |
| Backlinks | 5% | backlinks |
| Platform-Specific | 3% | shopify/woo/etc. |
| Social/OG | 2% | social |

*If Playwright is not installed, the 8% Visual weight is redistributed proportionally across the other 11 categories.*

Score = Σ (category_score × weight)

---

## Sub-Skill Architecture

Each sub-skill `SKILL.md` follows a consistent structure:

```markdown
# JewelSEO [Sub-Skill Name]

## Role
[What this sub-skill does and why]

## Activation
[Which commands trigger this skill]

## Prerequisites
[What to fetch/check first]

## Analysis Framework
[Specific checks to run, organized by priority]

## Scoring
[How to calculate the sub-score]

## Output Format
[What to include in the report section]

## Code Fixes
[Ready-to-use code for common fixes]

## Canadian Context
[Canada-specific additions where applicable]
```

---

## Agent Architecture

Each agent in `agents/` is a specialized subagent definition:

```markdown
---
name: jewelseo-[name]
description: [One-line description of what this agent analyzes]
---

# [Agent Name] Agent

## Role
[Detailed role description]

## Input
- URL: The jewelry store URL to analyze
- Platform: Detected platform type

## Checks
[Exhaustive checklist of what to verify]

## Output Format
Return a JSON object:
{
  "agent": "[name]",
  "score": [0-100],
  "grade": "[A-F]",
  "critical_issues": [],
  "high_issues": [],
  "warnings": [],
  "passing": [],
  "excellent": []
}
```

---

## Installation Mechanics

The install scripts copy files to Claude Code's skills and agents directories:

```
~/.claude/
├── skills/
│   ├── jewelseo/          ← Copied from JewelSEO/jewelseo/
│   ├── jewelseo-audit/    ← Copied from JewelSEO/jewelseo-audit/
│   └── ... (18 more skill folders)
├── agents/
│   ├── jewelseo-technical.md   ← Copied from JewelSEO/agents/
│   └── ... (10 more agent files)
└── jewelseo-scripts/           ← Copied from JewelSEO/scripts/
```

Claude Code automatically discovers skills in `~/.claude/skills/` and agents in `~/.claude/agents/`.

---

## Design Decisions

### Why jewelry-specific instead of generic?

Generic SEO tools don't know:
- That "diamond" can mean conflict-free, lab-grown, or natural — each needing different schema
- That Shopify's `/collections/name/products/handle` URLs create duplicate content
- That jewelry images must be 1000×1000px minimum for zoom functionality
- That Canadian jewelry stores need AODA compliance (Ontario law)
- That supplier-provided product descriptions (Stuller, RapNet) create duplicate content at scale

### Why up to 11 parallel agents for full audits?

SEO has 10+ distinct domains (technical, content, schema, local, visual, etc.). Running them in parallel:
- Reduces audit time from 50+ minutes to ~10-15 minutes
- Allows each agent to be a true specialist (focused system prompt)
- Produces more accurate scores per category
- The 11th agent (visual) gracefully skips if Playwright is not installed

### Why reference files instead of embedding all data?

20 reference files × ~2000 lines each = 40,000+ lines of jewelry industry data. Loading all of it into every prompt would:
- Waste tokens on irrelevant information
- Push relevant context out of the model's attention window
- Slow down every command unnecessarily

Loading only what's relevant (RAG pattern) keeps responses fast and focused.

---

*For installation help, see [Getting Started](getting-started.md).*
*For all commands, see [Commands Reference](commands-reference.md).*
