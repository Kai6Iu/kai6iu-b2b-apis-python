# `kai6iu-b2b-apis` — Zero-Dependency Python SDK for 20 Live RapidAPI B2B APIs

Call **20 production Cloudflare Edge REST APIs (25 merged services)** from Python 3.9+ with **zero external dependencies** (pure stdlib `urllib`).

- **Interactive 20-API Directory**: https://kai6iu-api-directory.pages.dev/
- **20 Free Zero-Signup Online Web Tools**: https://kai6iu-dev-tools.pages.dev/
- **2027 Affordable API Comparison Guides (EN & 日本語)**: https://kai6iu-api-guides.pages.dev/

## Install

```bash
pip install git+https://github.com/Kai6Iu/kai6iu-b2b-apis-python.git
```

## Quickstart

```python
from kai6iu_apis import Kai6IuClient

api = Kai6IuClient(rapidapi_key="YOUR_RAPIDAPI_KEY")

# US SEC EDGAR XBRL Financials ($4.99/mo PRO + Free tier)
print(api.sec_financials("NVDA"))

# Multi-Exchange Crypto Arbitrage Spread (Kraken + Coinbase + Bitstamp, $3.99/mo)
print(api.crypto_arbitrage("BTC", "USD"))

# URL to Clean LLM-Ready Markdown ($2.99/mo)
print(api.url_to_markdown("https://example.com"))

# Sub-10ms LLM PII & Secret Redactor ($2.99/mo)
print(api.redact_pii("Email alice@acme.io key AKIAIOSFODNN7EXAMPLE"))

# Email Deliverability + Disposable + Live MX/SPF/DMARC ($3.99/mo)
print(api.verify_email("hello@github.com"))

# 115-Country Public Holidays & Business Days ($2.99/mo)
print(api.add_business_days("JP", "2026-12-31", 5))
```

## Subscribe on RapidAPI Hub (Free Tier + `$2.99–$4.99/mo` PRO)

All 20 endpoints share a single RapidAPI account key: browse & subscribe at https://kai6iu-api-directory.pages.dev/

## License

MIT License.
