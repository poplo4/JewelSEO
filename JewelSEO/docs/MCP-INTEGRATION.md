# JewelSEO MCP Integration Guide

> Connecting JewelSEO to real data sources via the Model Context Protocol.

---

## What is MCP?

The Model Context Protocol (MCP) is an open protocol that allows Claude to connect directly to external data sources and tools — including live website data, Google Search Console, analytics platforms, and more.

With MCP connections, JewelSEO can move beyond analyzing publicly visible HTML and access:
- **Real keyword rankings** from Search Console
- **Actual traffic data** from Google Analytics
- **Live Core Web Vitals** from CrUX/PageSpeed API
- **Backlink data** from Ahrefs/SEMrush (if connected)
- **Product inventory** from Shopify Admin API

---

## Currently Supported MCP Connections

### Google Search Console MCP

Gives JewelSEO access to real ranking data, impressions, clicks, and crawl errors.

**Setup:**
1. Install the Google Search Console MCP server (if available for your Claude Code version)
2. Authenticate with your Google account
3. JewelSEO will automatically use ranking data when available

**Enhanced capabilities with GSC connected:**
- Real keyword rankings for your store (not estimated)
- Actual click-through rates per page
- Crawl errors and coverage issues from Google's perspective
- Search appearance data (rich results confirmed vs estimated)

---

### Shopify Admin API MCP

Connects directly to your Shopify store for deeper product data analysis.

**Setup:**
1. Generate a Shopify Admin API access token (read-only scopes sufficient)
2. Configure in Claude Code settings or via MCP server setup
3. JewelSEO's Shopify sub-skill will use live data when available

**Enhanced capabilities with Shopify API connected:**
- Full product inventory scan (not just publicly visible products)
- Metafield data (existing schema, custom fields)
- Product variant completeness audit
- Collection-product relationship mapping
- Image alt text audit across all product images (including unpublished)

---

### PageSpeed Insights API MCP

Real Core Web Vitals measurements from Google's infrastructure.

**Setup:**
1. Get a free Google PageSpeed Insights API key
2. Configure in Claude Code MCP settings

**Enhanced capabilities:**
- Actual CWV measurements (not estimated from HTML analysis)
- Field data vs lab data comparison
- Historical CWV trends
- Mobile vs desktop CWV breakdown

---

## Without MCP (Default Mode)

JewelSEO works fully without any MCP connections. In default mode:

| Data Point | Without MCP | With MCP |
|---|---|---|
| Core Web Vitals | Estimated from HTML/scripts | Real measurements from Google |
| Keyword rankings | Not available | Real positions from GSC |
| Traffic data | Not available | Real clicks/impressions |
| Schema detection | Page source analysis | Confirmed by Google's renderer |
| Product images | Publicly visible only | All products including unpublished |
| Crawl errors | Inferred from robots.txt/redirects | Real GSC crawl data |

---

## Future MCP Integrations (Roadmap)

These are planned for future versions of JewelSEO:

### Ahrefs / SEMrush MCP
- Real Domain Authority scores
- Actual backlink counts and referring domains
- Competitor keyword gap (real data)
- Content gap analysis with search volumes

### Google Merchant Center MCP
- Feed submission status
- Disapproved products with reasons
- Shopping ad performance data
- Product category mapping validation

### Shopify Partner API MCP
- Multi-store auditing for agencies
- Theme code analysis
- App performance impact measurement

---

## Setting Up MCP Servers

MCP servers are configured in your Claude Code settings file:

**Windows:** `C:\Users\[Username]\.claude\settings.json`
**macOS/Linux:** `~/.claude/settings.json`

Example configuration:
```json
{
  "mcpServers": {
    "pagespeed": {
      "command": "npx",
      "args": ["-y", "@modelcontextprotocol/server-pagespeed"],
      "env": {
        "PAGESPEED_API_KEY": "your-api-key-here"
      }
    }
  }
}
```

Refer to the [Claude Code MCP documentation](https://docs.anthropic.com/claude/docs/mcp) for the latest setup instructions.

---

## Privacy Note

When MCP is connected to live store data:
- Data is processed locally via Claude Code — not sent to third-party servers
- API calls go directly from your machine to the respective API
- No JewelSEO data is stored externally
- Store credentials/tokens stay in your local settings file

---

*JewelSEO MCP integration is optional. The tool provides significant value in its default (no-MCP) mode.*

*Docs updated: 2026-02-24*
