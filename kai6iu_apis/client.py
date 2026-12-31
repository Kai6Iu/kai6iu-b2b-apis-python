"""Zero-dependency Python client for all 20 Kai6Iu RapidAPI Hub B2B APIs (25 live services)."""
from __future__ import annotations

import json
import os
import urllib.parse
import urllib.request
from typing import Any, Dict, Optional

ENDPOINTS: Dict[str, str] = {
    "markdown": "url-to-clean-markdown-ai-article-extractor-api.p.rapidapi.com",
    "pii": "llm-pii-redactor-secret-scanner-nlp-readability-api.p.rapidapi.com",
    "sec": "us-sec-edgar-company-filings-cik-xbrl-financials.p.rapidapi.com",
    "crypto": "real-time-crypto-ticker-arbitrage-spread-ohlc.p.rapidapi.com",
    "fincheck": "live-ecb-currency-converter-iban-tax-id-validator.p.rapidapi.com",
    "jobs": "global-remote-tech-jobs-aggregator-search-api.p.rapidapi.com",
    "weather": "global-weather-forecast-air-quality-aqi-uv-index.p.rapidapi.com",
    "email": "email-validator-disposable-live-mx-spf-dmarc.p.rapidapi.com",
    "domain": "domain-whois-rdap-live-dns-email-security-audit.p.rapidapi.com",
    "secpkg": "open-source-package-cve-vulnerability-license-eol.p.rapidapi.com",
    "seo": "on-page-seo-audit-sitemap-xml-parser-ai-bot-checker.p.rapidapi.com",
    "meta": "website-metadata-opengraph-tech-stack-llms-txt.p.rapidapi.com",
    "ipua": "live-ip-geolocation-asn-abuse-ai-bot-user-agent.p.rapidapi.com",
    "geo": "global-postal-zip-code-city-geocoding-distance-api.p.rapidapi.com",
    "holidays": "global-public-holidays-business-days-calculator.p.rapidapi.com",
    "barcode": "global-barcode-upc-ean-product-nutrition-lookup-api.p.rapidapi.com",
    "scholar": "academic-papers-doi-citations-arxiv-search-api.p.rapidapi.com",
    "rss": "universal-rss-atom-podcast-feed-to-clean-json-api.p.rapidapi.com",
    "tariff": "global-landed-cost-hs-tariff-api.p.rapidapi.com",
    "status": "ai-cloud-vendor-live-status-sla-pulse.p.rapidapi.com",
}


class Kai6IuClient:
    """Typed, zero-dependency Python client using stdlib urllib against RapidAPI Hub."""

    def __init__(self, rapidapi_key: Optional[str] = None, timeout: int = 20) -> None:
        self.api_key = rapidapi_key or os.environ.get("RAPIDAPI_KEY", "")
        self.timeout = timeout

    def _get(self, service: str, path: str, params: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
        if not self.api_key:
            raise ValueError("Missing RAPIDAPI_KEY. Subscribe free or PRO ($2.99-$4.99/mo): https://kai6iu-api-directory.pages.dev/")
        host = ENDPOINTS[service]
        clean = {k: v for k, v in (params or {}).items() if v is not None}
        qs = urllib.parse.urlencode(clean)
        url = f"https://{host}{path}" + (f"?{qs}" if qs else "")
        req = urllib.request.Request(
            url,
            headers={"x-rapidapi-host": host, "x-rapidapi-key": self.api_key, "User-Agent": "kai6iu-b2b-apis-python/1.0.0"},
        )
        with urllib.request.urlopen(req, timeout=self.timeout) as resp:
            return json.loads(resp.read().decode("utf-8"))

    # AI / RAG / Safety
    def url_to_markdown(self, url: str, max_chars: int = 20000) -> Dict[str, Any]:
        return self._get("markdown", "/v1/extract", {"url": url, "maxChars": max_chars})

    def redact_pii(self, text: str) -> Dict[str, Any]:
        return self._get("pii", "/v1/redact", {"text": text})

    def validate_phone(self, number: str, default_country: Optional[str] = None) -> Dict[str, Any]:
        return self._get("pii", "/v1/phone", {"number": number, "defaultCountry": default_country})

    def calculate_vat(self, country: str, amount: float = 100.0) -> Dict[str, Any]:
        return self._get("pii", "/v1/vat", {"country": country, "amount": amount})

    # Finance / Crypto / FX
    def sec_financials(self, ticker: str) -> Dict[str, Any]:
        return self._get("sec", "/v1/financials", {"ticker": ticker})

    def sec_company_filings(self, ticker: str, forms: str = "10-K,10-Q,8-K", limit: int = 10) -> Dict[str, Any]:
        return self._get("sec", "/v1/company", {"ticker": ticker, "forms": forms, "limit": limit})

    def crypto_arbitrage(self, symbol: str = "BTC", quote: str = "USD") -> Dict[str, Any]:
        return self._get("crypto", "/v1/ticker", {"symbol": symbol, "quote": quote})

    def ecb_convert(self, from_cur: str, to_cur: str, amount: float = 100.0) -> Dict[str, Any]:
        return self._get("fincheck", "/v1/convert", {"from": from_cur, "to": to_cur, "amount": amount})

    def validate_iban(self, iban: str) -> Dict[str, Any]:
        return self._get("fincheck", "/v1/iban", {"iban": iban})

    def validate_tax_id(self, tax_id: str, id_type: Optional[str] = None) -> Dict[str, Any]:
        return self._get("fincheck", "/v1/tax-id", {"id": tax_id, "type": id_type})

    # Security / SEO / Email / Domain / IP
    def verify_email(self, email: str) -> Dict[str, Any]:
        return self._get("email", "/v1/verify", {"email": email})

    def domain_rdap_audit(self, domain: str) -> Dict[str, Any]:
        return self._get("domain", "/v1/lookup", {"domain": domain})

    def audit_seo(self, url: str) -> Dict[str, Any]:
        return self._get("seo", "/v1/audit", {"url": url})

    def extract_meta_tech_stack(self, url: str) -> Dict[str, Any]:
        return self._get("meta", "/v1/extract", {"url": url})

    def audit_package_cve(self, ecosystem: str, name: str, version: Optional[str] = None) -> Dict[str, Any]:
        return self._get("secpkg", "/v1/audit", {"ecosystem": ecosystem, "name": name, "version": version})

    def lookup_ip(self, ip: str) -> Dict[str, Any]:
        return self._get("ipua", "/v1/ip", {"ip": ip})

    # Everyday / Jobs / Weather / Hazards / Food / Research / Trade
    def search_remote_jobs(self, q: Optional[str] = None, limit: int = 20) -> Dict[str, Any]:
        return self._get("jobs", "/v1/search", {"q": q, "limit": limit})

    def weather_aqi(self, city: str, days: int = 5) -> Dict[str, Any]:
        return self._get("weather", "/v1/forecast", {"city": city, "days": days})

    def earthquakes(self, min_magnitude: float = 4.5, limit: int = 15) -> Dict[str, Any]:
        return self._get("weather", "/v1/earthquakes", {"minMagnitude": min_magnitude, "limit": limit})

    def add_business_days(self, country: str, start: str, days: int) -> Dict[str, Any]:
        return self._get("holidays", "/v1/add-business-days", {"country": country, "start": start, "days": days})

    def lookup_barcode(self, code: str) -> Dict[str, Any]:
        return self._get("barcode", "/v1/lookup", {"code": code})

    def fda_recalls(self, recall_type: str = "food", q: Optional[str] = None, limit: int = 10) -> Dict[str, Any]:
        return self._get("barcode", "/v1/fda-recalls", {"type": recall_type, "q": q, "limit": limit})

    def lookup_doi(self, doi: str) -> Dict[str, Any]:
        return self._get("scholar", "/v1/doi", {"doi": doi})

    def lookup_isbn(self, isbn: str) -> Dict[str, Any]:
        return self._get("scholar", "/v1/isbn", {"isbn": isbn})

    def parse_rss(self, url: str, limit: int = 10) -> Dict[str, Any]:
        return self._get("rss", "/v1/parse", {"url": url, "limit": limit})

    def lookup_postal(self, country: str, code: str) -> Dict[str, Any]:
        return self._get("geo", "/v1/postal", {"country": country, "code": code})

    def landed_cost(self, hs_code: str, origin: str, destination: str, quantity: int, fob_unit_usd: float, retail_unit_usd: float) -> Dict[str, Any]:
        return self._get("tariff", "/v1/calculate", {"hsCode": hs_code, "origin": origin, "destination": destination, "quantity": quantity, "fobUnitUsd": fob_unit_usd, "retailUnitUsd": retail_unit_usd})

    def vendor_status(self, vendors: str = "openai,anthropic,github,cloudflare") -> Dict[str, Any]:
        return self._get("status", "/v1/status", {"vendors": vendors})
