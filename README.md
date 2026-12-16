# Zero-Browser MCP & Data Intelligence Toolkit (for Claude, Cursor, LangChain & n8n)

Drop-in **Model Context Protocol (MCP)** config and zero-dependency **Node.js / Python** clients for 5 fast, deterministic, zero-browser data extraction APIs hosted on [Apify Store](https://apify.com/colossal_mechanism).

Built without headless browser overhead (runs at 256 MB memory, sub-second latency, strict SSRF protection, transparent Pay-per-Event pricing).

## Available Production Tools

| Tool | Best For | Apify Store Actor | Ready-to-Run Public Task | Starting Price |
|---|---|---|---|---|
| **Website Intelligence, SEO/GEO & RAG Markdown** | Clean LLM Markdown, `llms.txt` / `robots.txt` / JSON-LD audit, 0–100 SEO/GEO score, tech stack | [`web-intel-rag-mcp`](https://apify.com/colossal_mechanism/web-intel-rag-mcp) | [`ai-rag-markdown-llms-txt-extractor`](https://apify.com/colossal_mechanism/web-intel-rag-mcp/ai-rag-markdown-llms-txt-extractor) | `$3 / 1,000 URLs` |
| **Email & Domain DNS/MX/SPF/DMARC/SSL Verifier** | Zero-SMTP B2B lead enrichment, mail host detection (Google Workspace / M365), disposable check | [`email-domain-intel-api`](https://apify.com/colossal_mechanism/email-domain-intel-api) | [`b2b-email-mx-spf-dmarc-verifier`](https://apify.com/colossal_mechanism/email-domain-intel-api/b2b-email-mx-spf-dmarc-verifier) | `$2 / 1,000 domains` |
| **Multi-ATS Jobs & Hiring Signals API** | Greenhouse, Lever, Ashby, SmartRecruiters & Workable structured jobs, salaries & remote flags | [`ats-jobs-intel-api`](https://apify.com/colossal_mechanism/ats-jobs-intel-api) | [`tech-company-ats-hiring-tracker`](https://apify.com/colossal_mechanism/ats-jobs-intel-api/tech-company-ats-hiring-tracker) | `$2 / 1,000 jobs` |
| **Shopify Store Analyzer & Product Catalog API** | Products, SKU pricing stats, collections, Klaviyo/Yotpo/Recharge apps & ad pixels | [`shopify-store-intel-api`](https://apify.com/colossal_mechanism/shopify-store-intel-api) | [`shopify-apps-pixels-catalog-analyzer`](https://apify.com/colossal_mechanism/shopify-store-intel-api/shopify-apps-pixels-catalog-analyzer) | `$5 / 1,000 stores` |
| **WooCommerce Store Analyzer & Plugin Intel API** | Public WooCommerce Store API v1 + JSON-LD products, categories, WordPress plugins & ad pixels | [`woocommerce-store-intel-api`](https://apify.com/colossal_mechanism/woocommerce-store-intel-api) | [`woocommerce-product-catalog-audit`](https://apify.com/colossal_mechanism/woocommerce-store-intel-api/woocommerce-product-catalog-audit) | `$4 / 1,000 stores` |

> Also see our live [Web API Directory & Free Export CBM Calculator](https://titititioooo.github.io/tradeops-pro/apis.html).

## 1-Minute Setup for Claude Desktop / Cursor / Windsurf (MCP)

Copy [`mcp.json`](./mcp.json) into your MCP client config and add your free or paid Apify API token:

```json
{
  "mcpServers": {
    "apify-data-intel": {
      "command": "npx",
      "args": [
        "-y",
        "@apify/actors-mcp-server",
        "--actors",
        "colossal_mechanism/web-intel-rag-mcp,colossal_mechanism/email-domain-intel-api,colossal_mechanism/ats-jobs-intel-api,colossal_mechanism/shopify-store-intel-api,colossal_mechanism/woocommerce-store-intel-api"
      ],
      "env": {
        "APIFY_TOKEN": "YOUR_APIFY_API_TOKEN"
      }
    }
  }
}
```

## Quick Start: Node.js 20+ (Zero Dependencies)

```js
import { ApifyIntelClient } from './sdk/client.mjs';

const client = new ApifyIntelClient(process.env.APIFY_TOKEN);

const site = await client.analyzeWebsite(['https://apify.com']);
const domain = await client.verifyDomains(['github.com', 'mailinator.com']);
const woo = await client.analyzeWooCommerce(['https://woocommerce.com/'], 20);
```

## Quick Start: Python 3 (Zero Dependencies)

```python
import os
from sdk.client import ApifyIntelClient

client = ApifyIntelClient(os.environ["APIFY_TOKEN"])
items = client.analyze_website(["https://apify.com"])
print(items[0]["seoGeoScore"])
```

## License

MIT
