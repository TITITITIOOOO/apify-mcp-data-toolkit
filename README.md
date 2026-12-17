# Zero-Browser MCP & Data Intelligence Toolkit (for Claude, Cursor, Windsurf, n8n & Dify)

Drop-in **Model Context Protocol (MCP)** configuration, **n8n / Dify HTTP snippets**, and zero-dependency **Node.js / Python** clients for **10 fast, deterministic, zero-browser data extraction APIs** hosted on [Apify Store](https://apify.com/colossal_mechanism).

- **Zero headless browser overhead**: runs at 256 MB RAM with sub-second HTTP latency.
- **Strict SSRF protection**: blocks private/metadata IP ranges across redirect hops.
- **Transparent Pay-per-Event pricing**: pay only for actual extracted items or audits.
- **Live Web Documentation & API Explorer**: [https://titititioooo.github.io/apify-mcp-data-toolkit/](https://titititioooo.github.io/apify-mcp-data-toolkit/)

## Production Tool Suite (10 Zero-Browser APIs)

### Live Now on Apify Store

| Tool | Best For | Apify Store Actor | Public SEO Task | Starting Price |
|---|---|---|---|---|
| **Website Intelligence, SEO/GEO & RAG Markdown** | Clean LLM Markdown, `llms.txt` / `robots.txt` / JSON-LD audit, 0–100 SEO/GEO score, tech stack | [`web-intel-rag-mcp`](https://apify.com/colossal_mechanism/web-intel-rag-mcp) | [`ai-rag-markdown-llms-txt-extractor`](https://apify.com/colossal_mechanism/web-intel-rag-mcp/ai-rag-markdown-llms-txt-extractor) | `$3 / 1,000 URLs` |
| **Email & Domain DNS/MX/SPF/DMARC/SSL Verifier** | Zero-SMTP B2B lead enrichment, mail host detection (Google Workspace / M365), disposable check | [`email-domain-intel-api`](https://apify.com/colossal_mechanism/email-domain-intel-api) | [`b2b-email-mx-spf-dmarc-verifier`](https://apify.com/colossal_mechanism/email-domain-intel-api/b2b-email-mx-spf-dmarc-verifier) | `$2 / 1,000 domains` |
| **Multi-ATS Jobs & Hiring Signals API** | Greenhouse, Lever, Ashby, SmartRecruiters & Workable structured jobs, salaries & remote flags | [`ats-jobs-intel-api`](https://apify.com/colossal_mechanism/ats-jobs-intel-api) | [`tech-company-ats-hiring-tracker`](https://apify.com/colossal_mechanism/ats-jobs-intel-api/tech-company-ats-hiring-tracker) | `$2 / 1,000 jobs` |
| **Shopify Store Analyzer & Product Catalog API** | Products, SKU pricing stats, collections, Klaviyo/Yotpo/Recharge apps & ad pixels | [`shopify-store-intel-api`](https://apify.com/colossal_mechanism/shopify-store-intel-api) | [`shopify-apps-pixels-catalog-analyzer`](https://apify.com/colossal_mechanism/shopify-store-intel-api/shopify-apps-pixels-catalog-analyzer) | `$5 / 1,000 stores` |
| **WooCommerce Store Analyzer & Plugin Intel API** | Public WooCommerce Store API v1 + JSON-LD products, categories, WordPress plugins & ad pixels | [`woocommerce-store-intel-api`](https://apify.com/colossal_mechanism/woocommerce-store-intel-api) | [`woocommerce-product-catalog-audit`](https://apify.com/colossal_mechanism/woocommerce-store-intel-api/woocommerce-product-catalog-audit) | `$4 / 1,000 stores` |

### Wave 2 Release (Launching Dec 17, 2026)

| Tool | Best For | Actor Slug | Starting Price |
|---|---|---|---|
| **Technical SEO Sitemap & Broken Link Auditor** | `robots.txt`, XML sitemaps, 4xx/5xx broken links, redirect chains, canonicals & 50+ tech signatures | `colossal_mechanism/seo-sitemap-broken-link-api` | `$5 / 1,000 sites` |
| **Domain WHOIS/RDAP, Expiry Risk & SSL Monitor** | Official IANA RDAP JSON, registrar, domain age, expiry countdown, DNSSEC, transfer lock & TLS | `colossal_mechanism/domain-whois-rdap-intel-api` | `$3 / 1,000 domains` |
| **Multi-Feed RSS, Atom & News Sitemap AI Digest** | Up to 100 RSS/Atom/News Sitemaps deduplicated into clean LLM/RAG plaintext JSON | `colossal_mechanism/rss-atom-news-digest-api` | `$2 / 1,000 feeds` |
| **PDF URL to Clean Markdown & RAG Chunks API** | Public PDF URLs to clean Markdown, heading hierarchy, hyperlinks & page-anchored overlapping RAG chunks | `colossal_mechanism/pdf-to-markdown-rag-api` | `$5 / 1,000 PDFs` |
| **Apple Podcasts & RSS Audio/Host Email Extractor** | Show metadata, public iTunes owner emails, MP3/M4A URLs, Podcasting 2.0 transcripts & sponsor links | `colossal_mechanism/podcast-rss-intel-api` | `$4 / 1,000 shows` |

## 1-Minute Setup for Claude Desktop / Cursor / Windsurf (MCP)

Copy [`mcp.json`](./mcp.json) into your MCP client config and insert your free or paid Apify API token:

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

## Direct REST Integration (n8n, Make.com, Dify, curl)

Every tool supports a single synchronous POST call returning clean JSON dataset items:

```bash
curl -X POST "https://api.apify.com/v2/acts/colossal_mechanism~web-intel-rag-mcp/run-sync-get-dataset-items?memory=256" \
  -H "Authorization: Bearer $APIFY_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"urls": ["https://apify.com"], "includeMarkdown": true}'
```

In **n8n** or **Dify**, drop an HTTP Request node pointing to `https://api.apify.com/v2/acts/<actor-slug>/run-sync-get-dataset-items?memory=256` with Header `Authorization: Bearer {{$env.APIFY_TOKEN}}`.

## Quick Start: Node.js 20+ (Zero Dependencies)

```js
import { ApifyIntelClient } from './sdk/client.mjs';

const client = new ApifyIntelClient(process.env.APIFY_TOKEN);

const site = await client.analyzeWebsite(['https://apify.com']);
const domain = await client.verifyDomains(['github.com', 'mailinator.com']);
const jobs = await client.fetchAtsJobs(['https://boards.greenhouse.io/stripe'], 25);
const shopify = await client.analyzeShopify(['https://allbirds.com'], 20);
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
