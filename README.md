# Justia Scraper API

Scrape Justia with a JSON API. This repo has working Python examples for DataGuru's Justia scraper APIs: Justia Lawyer Search and Justia Lawyer Details.

[DataGuru](https://dataguru.cc) runs the scraping, proxies, retries and parsing, and returns clean JSON. You pay only for successful requests, from $0.0012 per request, out of a prepaid balance: no subscription. New accounts get $1.00 of free credit.

## Justia APIs

| API | What it returns | Price | Page |
| --- | --- | --- | --- |
| [Justia Lawyer Search](#justia-lawyer-search) | Search Justia's US lawyer directory by state, city and practice area and get up to 40 lawyers per page with firms, phone numbers, addresses, ratings, experience, practice areas and law schools. | $0.0012 | [https://dataguru.cc/apis/justia-lawyer-search/](https://dataguru.cc/apis/justia-lawyer-search/) |
| [Justia Lawyer Details](#justia-lawyer-details) | Get a lawyer's Justia profile, including firm, offices, phone, website, ratings, practice areas, bar admissions, education, experience, awards, associations, languages and fees. | $0.0022 | [https://dataguru.cc/apis/justia-lawyer-details/](https://dataguru.cc/apis/justia-lawyer-details/) |

## Quick start

1. Create a free account and an API key at [dashboard.dataguru.cc](https://dashboard.dataguru.cc).
2. Install and run:

```bash
git clone https://github.com/dataguru-cc/justia-scraper-api.git
cd justia-scraper-api
pip install -r requirements.txt
export DATAGURU_API_KEY="your key"
python examples/sdk_example.py justia-lawyer-search
```

## Examples

Every example covers all 2 Justia APIs. Pass an API name to run just one; with no name each script runs them all, and each call is billed at the price above.

| File | Style | Run |
| --- | --- | --- |
| [`examples/sdk_example.py`](examples/sdk_example.py) | [DataGuru Python SDK](https://github.com/dataguru-cc/dataguru-python) (`pip install dataguru-sdk`), one function per API, saves JSON to `output/` | `python examples/sdk_example.py` |
| [`examples/requests_example.py`](examples/requests_example.py) | Plain `requests`, synchronous | `python examples/requests_example.py` |
| [`examples/async_example.py`](examples/async_example.py) | `asyncio` + `httpx`, concurrent with a limit | `python examples/async_example.py` |
| [`examples/scrapy_spider.py`](examples/scrapy_spider.py) | Scrapy spider, items to JSON/CSV | `scrapy runspider examples/scrapy_spider.py -O justia.json` |

All requests use the header `Authorization: Api-Key YOUR_API_KEY`. Errors return `{"success": false, "error": {"code", "message", "request_id"}}`, with HTTP 402 when the balance runs out and 429 (with `Retry-After`) when rate limited. Failed requests are not charged.

## API reference

### Justia Lawyer Search

Search Justia's US lawyer directory by state, city and practice area and get up to 40 lawyers per page with firms, phone numbers, addresses, ratings, experience, practice areas and law schools.

- Endpoint: `POST https://api.dataguru.cc/api/v1/justia/lawyers/search`
- Price: $0.0012 per successful request ($1.20 per 1,000)
- Rate limit: 60 requests/minute
- Page and live playground: https://dataguru.cc/apis/justia-lawyer-search/
- Documentation: https://dataguru.cc/documentation/justia-lawyer-search/

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `city` | string | no | City within the state, e.g. "Los Angeles". Leave empty for the whole state. |
| `limit` | integer | no | Maximum number of lawyers to return from the page (1-40). Default: `40`. |
| `page` | integer | no | Directory page number (40 lawyers per page). Default: `1`. |
| `practice_area` | string | no | Practice area, e.g. "Criminal Law", "Personal Injury", "Immigration Law" or "DUI & DWI". Leave empty for all lawyers. |
| `state` | string | yes | US state as a two-letter code or full name, e.g. "CA" or "New York". |

**Response fields:** `search_url`, `page_title`, `filters`, `page`, `has_next_page`, `returned_results`, `results`, `featured`, `error`, plus `_metadata`

```bash
curl -X POST "https://api.dataguru.cc/api/v1/justia/lawyers/search" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"state": "CA"}'
```

<details><summary>Response schema</summary>

Values are type placeholders from the API's published schema, not real data.

```json
{
  "search_url": "https://example.com/...",
  "page_title": "string",
  "filters": {
    "state": "string",
    "city": "string",
    "practice_area": "string"
  },
  "page": 0,
  "has_next_page": false,
  "returned_results": 0,
  "results": [
    {
      "profile_id": 0,
      "name": "string",
      "profile_url": "https://example.com/...",
      "photo_url": "https://example.com/...",
      "firm": "string",
      "phone": "string",
      "address": {
        "street": "string",
        "city": "string",
        "region": "string",
        "postal_code": "string",
        "country": "string"
      },
      "latitude": 0.0,
      "longitude": 0.0,
      "years_experience": 0,
      "summary": "string",
      "practice_areas": [
        "string"
      ],
      "law_schools": [
        "string"
      ],
      "free_consultation": false,
      "claimed_profile": false,
      "badges": [
        "string"
      ],
      "rating": 0.0,
      "rating_label": "string",
      "peer_reviews": 0
    }
  ],
  "featured": [
    {
      "profile_id": 0,
      "name": "string",
      "profile_url": "https://example.com/...",
      "photo_url": "https://example.com/...",
      "phone": "string",
      "serving": "string",
      "tagline": "string",
      "description": "string",
      "website": "string",
      "free_consultation": false,
      "rating": 0.0,
      "rating_label": "string",
      "peer_reviews": 0
    }
  ],
  "error": "string",
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "Justia Lawyer Search",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

</details>

### Justia Lawyer Details

Get a lawyer's Justia profile, including firm, offices, phone, website, ratings, practice areas, bar admissions, education, experience, awards, associations, languages and fees.

- Endpoint: `POST https://api.dataguru.cc/api/v1/justia/lawyers/details`
- Price: $0.0022 per successful request ($2.20 per 1,000)
- Rate limit: 60 requests/minute
- Page and live playground: https://dataguru.cc/apis/justia-lawyer-details/
- Documentation: https://dataguru.cc/documentation/justia-lawyer-details/

The examples find the `profile_url` with [Justia Lawyer Search](#justia-lawyer-search) first, then pass it to this API. Both calls are billed.

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `profile_url` | string | yes | Full Justia lawyer profile URL (e.g. https://lawyers.justia.com/lawyer/michael-eric-kraut-154028). |

**Response fields:** `profile_id`, `name`, `profile_url`, `photo_url`, `listing_tier`, `firm`, `phone`, `website`, `rating`, `rating_label`, `peer_reviews`, `client_reviews`, `years_experience`, `highlights`, `job_titles`, `biography`, `practice_areas`, `jurisdictions`, `offices`, `experience`, `education`, `awards`, `associations`, `languages`, `fees`, `video_conferencing`, `websites`, `social_profiles`, `badges`, `error`, plus `_metadata`

```bash
curl -X POST "https://api.dataguru.cc/api/v1/justia/lawyers/details" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"profile_url": "URL_FROM_SEARCH"}'
```

<details><summary>Response schema</summary>

Values are type placeholders from the API's published schema, not real data.

```json
{
  "profile_id": 0,
  "name": "string",
  "profile_url": "https://example.com/...",
  "photo_url": "https://example.com/...",
  "listing_tier": "string",
  "firm": "string",
  "phone": "string",
  "website": "string",
  "rating": 0.0,
  "rating_label": "string",
  "peer_reviews": 0,
  "client_reviews": 0,
  "years_experience": 0,
  "highlights": [
    "string"
  ],
  "job_titles": [
    "string"
  ],
  "biography": "string",
  "practice_areas": [
    {
      "name": "string",
      "sub_areas": [
        "string"
      ]
    }
  ],
  "jurisdictions": [
    {
      "jurisdiction": "string",
      "admitted_by": "string",
      "bar_number": "string",
      "admitted_since": 0
    }
  ],
  "offices": [
    {
      "name": "string",
      "note": "string",
      "street": "string",
      "city": "string",
      "region": "string",
      "postal_code": "string",
      "phone": "string",
      "latitude": 0.0,
      "longitude": 0.0,
      "hours": [
        {
          "day": "string",
          "hours": "string"
        }
      ]
    }
  ],
  "experience": [
    {
      "title": "string",
      "organization": "string",
      "years": "string",
      "details": "string"
    }
  ],
  "education": [
    {
      "school": "string",
      "degree": "string",
      "years": "string",
      "details": "string"
    }
  ],
  "awards": [
    {
      "award": "string",
      "issuer": "string",
      "year": 0,
      "details": "string"
    }
  ],
  "associations": [
    {
      "organization": "string",
      "role": "string",
      "years": "string",
      "details": "string"
    }
  ],
  "languages": [
    {
      "language": "string",
      "proficiency": "string"
    }
  ],
  "fees": [
    "string"
  ],
  "video_conferencing": [
    "string"
  ],
  "websites": [
    {
      "type": "string",
      "url": "https://example.com/...",
      "description": "string"
    }
  ],
  "social_profiles": [
    {
      "network": "string",
      "url": "https://example.com/..."
    }
  ],
  "badges": [
    "string"
  ],
  "error": "string",
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "Justia Lawyer Details",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

</details>

## More

- Python SDK and examples for all DataGuru APIs: [github.com/dataguru-cc/dataguru-python](https://github.com/dataguru-cc/dataguru-python) ([docs](https://dataguru-python.readthedocs.io/))
- Every API, with a live playground: [https://dataguru.cc/apis/](https://dataguru.cc/apis/)
- Use DataGuru from Claude, ChatGPT or Cursor through the MCP server: [https://dataguru.cc/mcp/](https://dataguru.cc/mcp/)
- Run thousands of inputs from a CSV at half price with batch jobs: [https://dataguru.cc/documentation/](https://dataguru.cc/documentation/)
- Other scraper APIs: [1688](https://github.com/dataguru-cc/1688-scraper-api), [Airbnb](https://github.com/dataguru-cc/airbnb-scraper-api), [Alibaba](https://github.com/dataguru-cc/alibaba-scraper-api), [AliExpress](https://github.com/dataguru-cc/aliexpress-scraper-api), [Amazon](https://github.com/dataguru-cc/amazon-scraper-api), [Apple App Store](https://github.com/dataguru-cc/apple-app-store-scraper-api), [arXiv](https://github.com/dataguru-cc/arxiv-scraper-api), [ASOS](https://github.com/dataguru-cc/asos-scraper-api), [Best Buy](https://github.com/dataguru-cc/best-buy-scraper-api), [Booking.com](https://github.com/dataguru-cc/booking-scraper-api), [Brave Search](https://github.com/dataguru-cc/brave-search-scraper-api), [CA State Bar](https://github.com/dataguru-cc/california-state-bar-scraper-api), [Capterra](https://github.com/dataguru-cc/capterra-scraper-api), [CoinGecko](https://github.com/dataguru-cc/coingecko-scraper-api), [CoinMarketCap](https://github.com/dataguru-cc/coinmarketcap-scraper-api), [Companies House](https://github.com/dataguru-cc/companies-house-scraper-api), [Costco](https://github.com/dataguru-cc/costco-scraper-api), [CourtListener](https://github.com/dataguru-cc/courtlistener-scraper-api), [Crunchbase](https://github.com/dataguru-cc/crunchbase-scraper-api), [Discord](https://github.com/dataguru-cc/discord-scraper-api), [DoorDash](https://github.com/dataguru-cc/doordash-scraper-api), [eBay](https://github.com/dataguru-cc/ebay-scraper-api), [Etsy](https://github.com/dataguru-cc/etsy-scraper-api), [Expedia](https://github.com/dataguru-cc/expedia-scraper-api), [Fiverr](https://github.com/dataguru-cc/fiverr-scraper-api), [FL Attorneys](https://github.com/dataguru-cc/florida-attorneys-scraper-api), [Flipkart](https://github.com/dataguru-cc/flipkart-scraper-api), [GitHub](https://github.com/dataguru-cc/github-scraper-api), [Glassdoor](https://github.com/dataguru-cc/glassdoor-scraper-api), [Google Flights](https://github.com/dataguru-cc/google-flights-scraper-api), [Google Patents](https://github.com/dataguru-cc/google-patents-scraper-api), [Google Play](https://github.com/dataguru-cc/google-play-scraper-api), [Google Scholar](https://github.com/dataguru-cc/google-scholar-scraper-api), [Google Search](https://github.com/dataguru-cc/google-search-scraper-api), [Grubhub](https://github.com/dataguru-cc/grubhub-scraper-api), [Home Depot](https://github.com/dataguru-cc/home-depot-scraper-api), [Hotels.com](https://github.com/dataguru-cc/hotels-com-scraper-api), [Instagram](https://github.com/dataguru-cc/instagram-scraper-api), [Investing.com](https://github.com/dataguru-cc/investing-com-scraper-api), [Kayak](https://github.com/dataguru-cc/kayak-scraper-api), [Kick](https://github.com/dataguru-cc/kick-scraper-api), [Lazada](https://github.com/dataguru-cc/lazada-scraper-api), [LinkedIn](https://github.com/dataguru-cc/linkedin-scraper-api), [MarketWatch](https://github.com/dataguru-cc/marketwatch-scraper-api), [Mercado Libre](https://github.com/dataguru-cc/mercado-libre-scraper-api), [Monster](https://github.com/dataguru-cc/monster-scraper-api), [NY Attorneys](https://github.com/dataguru-cc/new-york-attorneys-scraper-api), [OpenCorporates](https://github.com/dataguru-cc/opencorporates-scraper-api), [OpenTable](https://github.com/dataguru-cc/opentable-scraper-api), [PACER](https://github.com/dataguru-cc/pacer-scraper-api), [Pennsylvania Attorneys](https://github.com/dataguru-cc/pennsylvania-attorneys-scraper-api), [PitchBook](https://github.com/dataguru-cc/pitchbook-scraper-api), [Product Hunt](https://github.com/dataguru-cc/product-hunt-scraper-api), [PubMed](https://github.com/dataguru-cc/pubmed-scraper-api), [Reddit](https://github.com/dataguru-cc/reddit-scraper-api), [Redfin](https://github.com/dataguru-cc/redfin-scraper-api), [Resy](https://github.com/dataguru-cc/resy-scraper-api), [Rightmove](https://github.com/dataguru-cc/rightmove-scraper-api), [SEC EDGAR](https://github.com/dataguru-cc/sec-edgar-scraper-api), [Seeking Alpha](https://github.com/dataguru-cc/seeking-alpha-scraper-api), [Shopee](https://github.com/dataguru-cc/shopee-scraper-api), [Skyscanner](https://github.com/dataguru-cc/skyscanner-scraper-api), [Stack Overflow](https://github.com/dataguru-cc/stack-overflow-scraper-api), [Target](https://github.com/dataguru-cc/target-scraper-api), [TikTok](https://github.com/dataguru-cc/tiktok-scraper-api), [TradingView](https://github.com/dataguru-cc/tradingview-scraper-api), [TripAdvisor](https://github.com/dataguru-cc/tripadvisor-scraper-api), [Trulia](https://github.com/dataguru-cc/trulia-scraper-api), [TrustRadius](https://github.com/dataguru-cc/trustradius-scraper-api), [Twitch](https://github.com/dataguru-cc/twitch-scraper-api), [Uber Eats](https://github.com/dataguru-cc/uber-eats-scraper-api), [Upwork](https://github.com/dataguru-cc/upwork-scraper-api), [Vrbo](https://github.com/dataguru-cc/vrbo-scraper-api), [Walmart](https://github.com/dataguru-cc/walmart-scraper-api), [Wayfair](https://github.com/dataguru-cc/wayfair-scraper-api), [X (Twitter)](https://github.com/dataguru-cc/twitter-scraper-api), [Yahoo Finance](https://github.com/dataguru-cc/yahoo-finance-scraper-api), [YouTube](https://github.com/dataguru-cc/youtube-scraper-api), [Zillow](https://github.com/dataguru-cc/zillow-scraper-api), [ZoomInfo](https://github.com/dataguru-cc/zoominfo-scraper-api), [Zoopla](https://github.com/dataguru-cc/zoopla-scraper-api)

## License

The example code is MIT licensed. Use of the DataGuru API is subject to the [terms of service](https://dataguru.cc/terms/).
