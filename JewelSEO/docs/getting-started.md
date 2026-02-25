# Getting Started with JewelSEO

> Your first jewelry SEO audit in under 5 minutes.

---

## Prerequisites

- [Claude Code](https://github.com/anthropics/claude-code) installed and working
- A terminal (PowerShell on Windows, Terminal on macOS/Linux)
- The URL of a jewelry store to audit

---

## Step 1: Install JewelSEO

### Windows (PowerShell)

```powershell
cd "C:\Users\YourName\Desktop\JewelSEO"
.\install.ps1
```

### macOS / Linux

```bash
cd ~/Desktop/JewelSEO
chmod +x install.sh
./install.sh
```

### What the installer does

- Copies all 18 sub-skill folders to `~/.claude/skills/`
- Copies all 10 agent files to `~/.claude/agents/`
- Prints a confirmation message when complete

---

## Step 2: Verify Installation

Open Claude Code and type:

```
/jewelseo help
```

You should see the full command reference. If you get an error, see the [FAQ](faq.md).

---

## Step 3: Run Your First Audit

### Quick Check (2 minutes)

Get the top 5 critical issues immediately:

```
/jewelseo quick https://yourjewelrystore.com
```

**Example output:**
```
⚡ JewelSEO Quick Audit — yourstore.ca
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

Top 5 Critical Issues:

🔴 #1 — No Product schema markup
   Impact: Missing rich results eligibility
   Fix: /jewelseo schema https://yourstore.ca

🟠 #2 — 47 product images missing alt text
   Impact: Lost image search traffic
   Fix: /jewelseo images https://yourstore.ca

🟠 #3 — Duplicate content on collection URLs
   Impact: Shopify /collections/*/products/ URLs
   Fix: /jewelseo shopify https://yourstore.ca

🟡 #4 — No FAQ page (missing schema opportunity)
   Impact: AI Overview eligibility
   Fix: /jewelseo geo https://yourstore.ca

🟡 #5 — Google Business Profile incomplete
   Impact: Local search visibility
   Fix: /jewelseo local https://yourstore.ca
```

### Full Audit (10-15 minutes)

The comprehensive audit runs 10 specialized agents in parallel:

```
/jewelseo audit https://yourjewelrystore.com
```

This generates 4 output files in your current directory:
- `FULL-AUDIT-REPORT.md` — Complete findings
- `ACTION-PLAN.md` — Prioritized fix list
- `SCHEMA-GENERATED.json` — Ready-to-use JSON-LD
- `COMPETITOR-SNAPSHOT.md` — Top 3 competitor analysis

---

## Step 4: Deep-Dive Specific Areas

After the full audit, use targeted sub-skills to fix specific issues:

### Fix your product pages
```
/jewelseo product https://yourstore.com/products/14k-gold-diamond-ring
```

### Generate schema markup
```
/jewelseo schema https://yourjewelrystore.com
```

### Optimize for local search
```
/jewelseo local https://yourjewelrystore.com
```

### Fix Shopify-specific issues
```
/jewelseo shopify https://yourjewelrystore.com
```

---

## Step 5: Get Your SEO Health Score

Every audit produces a score:

```
╔══════════════════════════════════════════════╗
║  💎 JewelSEO Full Audit — yourstore.ca       ║
║  Store Type: Fine Jewelry | Platform: Shopify ║
╠══════════════════════════════════════════════╣
║  Overall Score: 73/100 (C+)                  ║
║  ████████████████████░░░░░░░░░░ 73%          ║
╠══════════════════════════════════════════════╣
║  Product Pages & Schema   62/100  🟡         ║
║  Technical SEO            81/100  🟢         ║
║  Content & E-E-A-T        68/100  🟡         ║
║  Image Optimization       55/100  🟠         ║
║  Local SEO                88/100  🟢         ║
║  AI/GEO Visibility        45/100  🔴         ║
║  Trust & Security         79/100  🟢         ║
╚══════════════════════════════════════════════╝
```

See [Scoring System](scoring-system.md) for full details on how scores are calculated.

---

## Common First-Time Use Cases

### "I just want to fix my Google Business Profile"
```
/jewelseo local https://yourstore.com
```

### "I want to add schema to my products"
```
/jewelseo schema https://yourstore.com/products/your-product
```

### "I'm on Shopify and have duplicate content issues"
```
/jewelseo shopify https://yourstore.com
```

### "I want to compare my store against a competitor"
```
/jewelseo compare https://mystore.com https://competitor.com
```

### "I'm a Canadian store and need AODA compliance"
```
/jewelseo accessibility https://yourstore.ca
```

---

## Next Steps

- Read the [Commands Reference](commands-reference.md) for all 20 commands
- See the [Architecture Guide](architecture.md) to understand how JewelSEO works
- Canadian stores: read the [Canadian Jewelry SEO Guide](canadian-jewelry-guide.md)
- Shopify stores: read the [Shopify SEO Guide](shopify-guide.md)

---

*Questions? See the [FAQ](faq.md) or open an issue on GitHub.*
