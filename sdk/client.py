"""Zero-dependency Python 3 client for colossal_mechanism's zero-browser Apify Data & MCP APIs."""
from __future__ import annotations
import json
import urllib.request
from typing import Any, Dict, List


class ApifyIntelClient:
    def __init__(self, token: str):
        if not token:
            raise ValueError("APIFY_TOKEN is required (get one at https://console.apify.com/settings/integrations)")
        self.token = token
        self.base = "https://api.apify.com/v2/acts"

    def run_sync(self, actor_slug: str, payload: Dict[str, Any], memory: int = 256, timeout: int = 120) -> List[Dict[str, Any]]:
        url = f"{self.base}/{actor_slug}/run-sync-get-dataset-items?memory={memory}&timeout={timeout}"
        req = urllib.request.Request(
            url,
            data=json.dumps(payload).encode("utf-8"),
            headers={"Authorization": f"Bearer {self.token}", "Content-Type": "application/json"},
            method="POST",
        )
        with urllib.request.urlopen(req, timeout=timeout + 15) as r:
            return json.loads(r.read().decode("utf-8"))

    def analyze_website(self, urls: List[str], include_markdown: bool = True) -> List[Dict[str, Any]]:
        return self.run_sync("colossal_mechanism~web-intel-rag-mcp", {"urls": urls, "includeMarkdown": include_markdown})

    def verify_domains(self, targets: List[str]) -> List[Dict[str, Any]]:
        return self.run_sync("colossal_mechanism~email-domain-intel-api", {"targets": targets})

    def fetch_ats_jobs(self, boards: List[Dict[str, str]], max_jobs_per_board: int = 50) -> List[Dict[str, Any]]:
        return self.run_sync("colossal_mechanism~ats-jobs-intel-api", {"boards": boards, "maxJobsPerBoard": max_jobs_per_board})

    def analyze_shopify(self, stores: List[str], max_products: int = 50) -> List[Dict[str, Any]]:
        return self.run_sync("colossal_mechanism~shopify-store-intel-api", {"stores": stores, "maxProductsPerStore": max_products})

    def analyze_woocommerce(self, stores: List[str], max_products: int = 50) -> List[Dict[str, Any]]:
        return self.run_sync("colossal_mechanism~woocommerce-store-intel-api", {"stores": stores, "maxProductsPerStore": max_products})

    def audit_seo_sitemap(self, start_urls: List[str], max_pages_per_site: int = 10) -> List[Dict[str, Any]]:
        return self.run_sync(
            "colossal_mechanism~seo-sitemap-broken-link-api",
            {"startUrls": [{"url": u} for u in start_urls], "maxPagesPerSite": max_pages_per_site},
        )

    def check_domain_rdap(self, domains: List[str], check_dns: bool = True, check_ssl: bool = True) -> List[Dict[str, Any]]:
        return self.run_sync(
            "colossal_mechanism~domain-whois-rdap-intel-api",
            {"domains": domains, "checkDns": check_dns, "checkSsl": check_ssl},
        )

    def fetch_rss_digest(self, feed_urls: List[str], max_items_per_feed: int = 20) -> List[Dict[str, Any]]:
        return self.run_sync(
            "colossal_mechanism~rss-atom-news-digest-api",
            {"feedUrls": feed_urls, "maxItemsPerFeed": max_items_per_feed, "deduplicate": True},
        )

    def pdf_to_markdown(self, pdf_urls: List[str], max_pages_per_pdf: int = 50, include_rag_chunks: bool = True) -> List[Dict[str, Any]]:
        return self.run_sync(
            "colossal_mechanism~pdf-to-markdown-rag-api",
            {"pdfUrls": pdf_urls, "maxPagesPerPdf": max_pages_per_pdf, "includeRagChunks": include_rag_chunks},
        )

    def analyze_podcast_rss(self, targets: List[str], max_episodes_per_show: int = 15) -> List[Dict[str, Any]]:
        return self.run_sync(
            "colossal_mechanism~podcast-rss-intel-api",
            {"targets": targets, "maxEpisodesPerShow": max_episodes_per_show, "extractSponsorLinks": True},
        )
