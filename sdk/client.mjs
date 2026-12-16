/**
 * Zero-dependency Node.js 20+ client for colossal_mechanism's zero-browser Apify Data & MCP APIs.
 * Usage:
 *   import { ApifyIntelClient } from './sdk/client.mjs';
 *   const client = new ApifyIntelClient(process.env.APIFY_TOKEN);
 *   const items = await client.analyzeWebsite(['https://apify.com']);
 */
export class ApifyIntelClient {
  constructor(token) {
    if (!token) throw new Error('APIFY_TOKEN is required (get one at https://console.apify.com/settings/integrations)');
    this.token = token;
    this.base = 'https://api.apify.com/v2/acts';
  }

  async runSync(actorSlug, input, { memory = 256, timeout = 120 } = {}) {
    const url = `${this.base}/${actorSlug}/run-sync-get-dataset-items?memory=${memory}&timeout=${timeout}`;
    const res = await fetch(url, {
      method: 'POST',
      headers: {
        Authorization: `Bearer ${this.token}`,
        'Content-Type': 'application/json',
      },
      body: JSON.stringify(input),
    });
    if (!res.ok) {
      throw new Error(`Apify ${actorSlug} failed (${res.status}): ${(await res.text()).slice(0, 300)}`);
    }
    return res.json();
  }

  analyzeWebsite(urls, opts = {}) {
    return this.runSync('colossal_mechanism~web-intel-rag-mcp', { urls, includeMarkdown: true, ...opts });
  }

  verifyDomains(targets) {
    return this.runSync('colossal_mechanism~email-domain-intel-api', { targets });
  }

  fetchAtsJobs(boards, maxJobsPerBoard = 50) {
    return this.runSync('colossal_mechanism~ats-jobs-intel-api', { boards, maxJobsPerBoard });
  }

  analyzeShopify(stores, maxProductsPerStore = 50) {
    return this.runSync('colossal_mechanism~shopify-store-intel-api', { stores, maxProductsPerStore });
  }

  analyzeWooCommerce(stores, maxProductsPerStore = 50) {
    return this.runSync('colossal_mechanism~woocommerce-store-intel-api', { stores, maxProductsPerStore });
  }

  auditSeoSitemap(startUrls, opts = {}) {
    const normalized = startUrls.map((u) => (typeof u === 'string' ? { url: u } : u));
    return this.runSync('colossal_mechanism~seo-sitemap-broken-link-api', { startUrls: normalized, ...opts });
  }

  checkDomainRdap(domains, opts = {}) {
    return this.runSync('colossal_mechanism~domain-whois-rdap-intel-api', { domains, checkDns: true, checkSsl: true, ...opts });
  }

  fetchRssDigest(feedUrls, opts = {}) {
    return this.runSync('colossal_mechanism~rss-atom-news-digest-api', { feedUrls, deduplicate: true, ...opts });
  }

  pdfToMarkdown(pdfUrls, opts = {}) {
    return this.runSync('colossal_mechanism~pdf-to-markdown-rag-api', { pdfUrls, includeRagChunks: true, ...opts });
  }

  analyzePodcastRss(targets, opts = {}) {
    return this.runSync('colossal_mechanism~podcast-rss-intel-api', { targets, extractSponsorLinks: true, ...opts });
  }
}
