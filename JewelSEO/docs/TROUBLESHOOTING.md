# JewelSEO Troubleshooting Guide

> Solutions to the most common installation, execution, and output problems.

---

## Installation Problems

### `/jewelseo help` not recognized after install

**Cause:** Claude Code hasn't loaded the new skills yet, or install failed silently.

**Fix:**
1. Restart Claude Code completely
2. Verify the install path manually:

**Windows:**
```powershell
Test-Path "$env:USERPROFILE\.claude\skills\jewelseo\SKILL.md"
# Should return: True
```

**macOS/Linux:**
```bash
test -f ~/.claude/skills/jewelseo/SKILL.md && echo "OK" || echo "MISSING"
```

If missing, rerun the installer:
```powershell
# Windows
cd "C:\Users\YourName\Desktop\JewelSEO"
.\install.ps1
```

---

### PowerShell execution policy error

**Error:** `install.ps1 cannot be loaded because running scripts is disabled`

**Fix:**
```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```
Then retry `.\install.ps1`.

---

### Permission denied on macOS/Linux

**Fix:**
```bash
chmod +x install.sh
./install.sh
```

If still failing:
```bash
sudo ./install.sh
```

---

### Skills installed but `/jewelseo` command shows wrong output

**Cause:** Old cached skill version. Claude Code may cache skill content.

**Fix:**
1. Run uninstall: `.\uninstall.ps1` or `./uninstall.sh`
2. Delete Claude Code's cache (if applicable)
3. Reinstall: `.\install.ps1` or `./install.sh`
4. Restart Claude Code

---

## Audit Execution Problems

### "Cannot access URL" or "Failed to fetch page"

**Cause:** Several possible reasons.

**Diagnosis:**
1. Open the URL in your browser — does it load?
2. Is there a Cloudflare challenge or bot detection?
3. Is the Shopify store in password-protected mode?

**Fix:**
- Make the store publicly accessible
- If behind a paywall/password, temporarily remove it for the audit
- Try the quick audit first: `/jewelseo quick https://yourstore.com`

---

### Audit times out or never finishes

**Cause:** The full audit spawns 10 agents — very large sites can be slow.

**Fix:**
- Use targeted sub-skills instead: `/jewelseo technical`, `/jewelseo schema`, etc.
- Use quick audit for a summary: `/jewelseo quick https://yourstore.com`
- Break the audit into parts over multiple sessions

---

### Platform detected incorrectly

**Symptom:** JewelSEO says "WooCommerce" but you're on Shopify.

**Fix:** Override manually:
```
/jewelseo audit https://yourstore.com --platform=shopify
```

Valid values: `shopify`, `woocommerce`, `bigcommerce`, `magento`, `squarespace`, `wix`, `custom`

---

### Store type detected incorrectly

**Fix:** Override manually:
```
/jewelseo audit https://yourstore.com --type=bridal
```

Valid values: `fine`, `fashion`, `bridal`, `custom`, `wholesale`, `estate`, `lab-grown`, `watch`, `repair`, `online-only`, `multi-location`, `canadian`

---

## Schema Problems

### Generated JSON-LD fails Google's Rich Results Test

**Common issues and fixes:**

| Error | Fix |
|---|---|
| `price` is not a number | Remove `$`, `,` — use `19.99` not `$1,999.99` |
| Invalid `availability` value | Use full URL: `https://schema.org/InStock` |
| Missing required `offers` | Add `offers` object with `price`, `priceCurrency`, `availability` |
| `@context` missing | Must be `"https://schema.org/"` (with trailing slash) |
| Date format wrong | Use ISO 8601: `2026-02-24` not `February 24, 2026` |

**Validate here:** https://search.google.com/test/rich-results

---

### Schema not showing in Google Search Console

**Cause:** Schema was added recently. Google takes 1–4 weeks to process.

**Actions:**
1. Verify the schema is actually in the page source (View Source → Ctrl+F for `application/ld+json`)
2. Request indexing in Google Search Console
3. Wait 2–4 weeks for rich results to appear in SERPs

---

## Scoring Problems

### Score seems too low / too high

The score reflects implementation quality, not current rankings. A new site can score 85/100 and not rank yet (age, links needed). A 10-year-old site can score 45/100 and rank well (momentum, links).

Score = "how well optimized" not "how well ranked."

---

### Score changed between audits on the same site

Minor variations are normal because:
- Page load time fluctuates (LCP/INP measurement)
- Schema detection may vary if JavaScript renders content late
- Content checks are qualitative

For consistency, run audits under similar conditions (same time of day, fresh cache).

---

## Output File Problems

### Generated files (FULL-AUDIT-REPORT.md) not found

**Cause:** Files are saved to your current working directory in Claude Code.

**Fix:** Check where you ran the command. Ask Claude: `What is my current working directory?`

Or specify a directory in the command:
```
/jewelseo audit https://yourstore.com
# Then ask: save the report to my Desktop
```

---

### Report is incomplete or cut off

**Cause:** Very large sites produce very large reports, which may hit Claude's output limits.

**Fix:** Split the audit:
```
/jewelseo technical https://yourstore.com
/jewelseo content https://yourstore.com
/jewelseo schema https://yourstore.com
```

Then manually combine the reports.

---

## Canadian-Specific Problems

### AODA audit flags things I can't fix on Shopify

**Situation:** Shopify's default theme has some AODA issues in the checkout that store owners can't directly edit (Shopify controls checkout styling).

**Fix:**
- Focus on issues you CAN fix: product page alt text, collection descriptions, color contrast in your customizable theme sections
- For Shopify-controlled checkout: Shopify is working on accessibility improvements; document your effort as due diligence
- Consider custom Shopify Plus checkout if AODA compliance is legally critical for your business

---

### hreflang tags showing errors for French pages

**Common mistakes:**

| Wrong | Right |
|---|---|
| `hreflang="fr"` | `hreflang="fr-ca"` (French Canada, not generic French) |
| `hreflang="en"` | `hreflang="en-ca"` (English Canada) |
| Missing `x-default` | Add `<link rel="alternate" hreflang="x-default" href="...">` |
| No reciprocal tags | French page must also link back to English page |

---

## Uninstall Problems

### Uninstall didn't remove all files

**Manual removal:**

**Windows:**
```powershell
Remove-Item "$env:USERPROFILE\.claude\skills\jewelseo*" -Recurse -Force
Remove-Item "$env:USERPROFILE\.claude\agents\jewelseo-*" -Force
```

**macOS/Linux:**
```bash
rm -rf ~/.claude/skills/jewelseo*
rm -f ~/.claude/agents/jewelseo-*
```

---

## Still having issues?

1. Check the [FAQ](faq.md) for more common questions
2. Verify you're using a current version of Claude Code
3. Open an issue at the JewelSEO GitHub repository with:
   - Your OS and Claude Code version
   - The exact command you ran
   - The exact error message
   - Whether the issue is with install, audit execution, or output

---

*JewelSEO — Built by Pulpo (Rochdi, Edmonton, Alberta, Canada)*
