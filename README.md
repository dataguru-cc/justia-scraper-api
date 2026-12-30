# Justia Scraper API

Scrape Justia with a JSON API. This repo has working Python examples for DataGuru's Justia scraper APIs: Justia Lawyer Search and Justia Lawyer Details.

[DataGuru](https://dataguru.cc) runs the scraping, proxies, retries and parsing, and returns clean JSON. You pay only for successful requests, from $0.0031 per request, out of a prepaid balance: no subscription. New accounts get $1.00 of free credit.

## Justia APIs

| API | What it returns | Price | Page |
| --- | --- | --- | --- |
| [Justia Lawyer Search](#justia-lawyer-search) | Search Justia's US lawyer directory by state, city and practice area and get up to 40 lawyers per page with firms, phone numbers, addresses, ratings, experience, practice areas and law schools. | $0.0036 | [https://dataguru.cc/apis/justia-lawyer-search/](https://dataguru.cc/apis/justia-lawyer-search/) |
| [Justia Lawyer Details](#justia-lawyer-details) | Get a lawyer's Justia profile, including firm, offices, phone, website, ratings, practice areas, bar admissions, education, experience, awards, associations, languages and fees. | $0.0031 | [https://dataguru.cc/apis/justia-lawyer-details/](https://dataguru.cc/apis/justia-lawyer-details/) |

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
- Price: $0.0036 per successful request ($3.60 per 1,000)
- Rate limit: 100 requests/minute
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
  "search_url": "https://www.justia.com/lawyers/personal-injury/california/los-angeles",
  "page_title": "Best Personal Injury Lawyers in Los Angeles, CA",
  "filters": {
    "state": "california",
    "city": "los-angeles",
    "practice_area": "personal-injury"
  },
  "page": 1,
  "has_next_page": true,
  "returned_results": 40,
  "results": [
    {
      "profile_id": 65163,
      "name": "Steven M. Sweat",
      "profile_url": "https://lawyers.justia.com/lawyer/steven-m-sweat-65163",
      "photo_url": "https://justatic.com/profile-images/65163-1712092424-sl.jpeg",
      "firm": "Steven M. Sweat, Personal Injury Lawyers, APC",
      "phone": "+1 555-0100",
      "address": {
        "street": "11500 W Olympic Blvd, #488",
        "city": "Los Angeles",
        "region": "CA",
        "postal_code": "90064",
        "country": null
      },
      "latitude": 34.0367902,
      "longitude": -118.4431785,
      "years_experience": 30,
      "summary": "Los Angeles, CA Personal Injury Attorney with 30 years of experience",
      "practice_areas": [
        "Personal Injury",
        "Employment",
        "Insurance Claims",
        "Products Liability"
      ],
      "law_schools": [
        "California Western School of Law",
        "Florida State University - Panama City campus"
      ],
      "free_consultation": true,
      "claimed_profile": true,
      "badges": [
        "Claimed Lawyer Profile",
        "Offers Video Conferencing",
        "Q&A",
        "LII Gold",
        "Social Media"
      ],
      "rating": 10.0,
      "rating_label": "Top Rated Lawyer 10/10",
      "peer_reviews": 4
    },
    {
      "profile_id": 98565,
      "name": "Juan J. Dominguez",
      "profile_url": "https://lawyers.justia.com/lawyer/juan-j-dominguez-98565",
      "photo_url": "https://justatic.com/profile-images/98565-1574204430-sl.jpg",
      "firm": "The Dominguez Firm, LLP",
      "phone": "+1 555-0100",
      "address": {
        "street": "3250 Wilshire Blvd, Suite 2200",
        "city": "Los Angeles",
        "region": "CA",
        "postal_code": "90010",
        "country": null
      },
      "latitude": 34.061086,
      "longitude": -118.2933151,
      "years_experience": 39,
      "summary": "Los Angeles, CA Personal Injury Attorney with 39 years of experience",
      "practice_areas": [
        "Personal Injury",
        "Employment",
        "Products Liability",
        "Workers' Comp"
      ],
      "law_schools": [
        "University of California Law San Francisco"
      ],
      "free_consultation": true,
      "claimed_profile": true,
      "badges": [
        "Claimed Lawyer Profile",
        "Offers Video Conferencing",
        "Q&A",
        "Social Media"
      ],
      "rating": 10.0,
      "rating_label": "Top Rated Lawyer 10/10",
      "peer_reviews": 8
    },
    {
      "profile_id": 1494612,
      "name": "Bobby Shamuilian",
      "profile_url": "https://lawyers.justia.com/lawyer/bobby-shamuilian-1494612",
      "photo_url": "https://justatic.com/profile-images/1494612-1785079881-sl.jpeg",
      "firm": "Los Angeles Criminal Defense Attorney at Law Bobby Shamuilian",
      "phone": "+1 555-0100",
      "address": {
        "street": "527 W 7th St #936",
        "city": "Los Angeles",
        "region": "CA",
        "postal_code": "90014",
        "country": null
      },
      "latitude": 34.0472327,
      "longitude": -118.2561416,
      "years_experience": 14,
      "summary": "Los Angeles, CA Personal Injury Lawyer with 14 years of experience",
      "practice_areas": [
        "Personal Injury",
        "Criminal",
        "DUI",
        "Domestic Violence"
      ],
      "law_schools": [
        "University of La Verne College of Law"
      ],
      "free_consultation": true,
      "claimed_profile": true,
      "badges": [
        "Claimed Lawyer Profile",
        "Offers Video Conferencing",
        "Social Media",
        "Responsive Law"
      ],
      "rating": 10.0,
      "rating_label": "Top Rated Lawyer 10/10",
      "peer_reviews": 2
    }
  ],
  "featured": [
    {
      "profile_id": 1523932,
      "name": "Scott A Ritsema",
      "profile_url": "https://lawyers.justia.com/lawyer/scott-a-ritsema-1523932",
      "photo_url": "https://justatic.com/profile-images/1523932-1763659743-s.jpeg",
      "phone": "+1 555-0100",
      "serving": "Personal Injury Lawyer Serving Los Angeles, CA",
      "tagline": "Experienced Personal Injury attorney, ready to fight for you!",
      "description": "I am a skilled and knowledgeable personal injury attorney, committed to helping those in the LA area. I will help you through every step of your case. Call or visit my website for more information.",
      "website": "https://www.justia.lawyer/1523932/ca-los-angeles-personal-injury.html?utm_source=justia&utm_medium=justia-lawyer-directory&utm_campaign=platinum-personal-injury-los-angeles-long-beach-glendale-ca",
      "free_consultation": true,
      "rating": 10.0,
      "rating_label": "Top Rated Lawyer 10/10",
      "peer_reviews": null
    },
    {
      "profile_id": 1756592,
      "name": "Rudolf Petrosyan",
      "profile_url": "https://lawyers.justia.com/lawyer/rudolf-petrosyan-1756592",
      "photo_url": "https://justatic.com/profile-images/1756592-1797019969-s.png",
      "phone": "+1 555-0100",
      "serving": "Personal Injury Lawyer Serving Los Angeles, CA",
      "tagline": "Aggressive, effective personal injury representation. Free consultation!",
      "description": "I am dedicated to representing accident and injury victims. I aggressively challenge insurance companies to get the maximum compensation owed to my clients. Let me advocate on your behalf. Call for a free consultation!",
      "website": "https://lorplaw.com/?utm_source=justia&utm_medium=justia-lawyer-directory&utm_campaign=gold-personal-injury-los-angeles-long-beach-glendale-ca",
      "free_consultation": true,
      "rating": 10.0,
      "rating_label": "Top Rated Lawyer 10/10",
      "peer_reviews": null
    },
    {
      "profile_id": 1483668,
      "name": "Ben Yeroushalmi",
      "profile_url": "https://lawyers.justia.com/lawyer/ben-yeroushalmi-1483668",
      "photo_url": "https://justatic.com/profile-images/1483668-1562708372-s.jpg",
      "phone": "+1 555-0100",
      "serving": "Personal Injury Lawyer Serving Los Angeles, CA",
      "tagline": "Free Consultation! Aggressive Representation for Personal Injury! Get Help Now!",
      "description": "I have extensive experience and success representing victims of personal injury. I passionately advocate for those harmed by the negligence of others! Visit my website to see testimonials. Call for a free consultation.",
      "website": "http://www.yeroushalmilaw.com/ben-yeroushalmi.html",
      "free_consultation": true,
      "rating": 10.0,
      "rating_label": "Top Rated Lawyer 10/10",
      "peer_reviews": null
    }
  ],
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
- Price: $0.0031 per successful request ($3.10 per 1,000)
- Rate limit: 100 requests/minute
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
  "profile_id": 154028,
  "name": "Michael Eric Kraut",
  "profile_url": "https://lawyers.justia.com/lawyer/michael-eric-kraut-154028",
  "photo_url": "https://justatic.com/profile-images/154028-1771530283-s.jpeg",
  "listing_tier": "Premium",
  "firm": "Kraut Law Group Criminal & DUI Lawyers",
  "phone": "+1 555-0100",
  "website": "https://www.losangelescriminallawyer.pro/",
  "rating": 10.0,
  "rating_label": "Top Rated Lawyer 10/10",
  "peer_reviews": 1,
  "client_reviews": 12,
  "years_experience": 33,
  "highlights": [
    "33 Years of experience",
    "Criminal Law, DUI & DWI, White Collar Crime...",
    "California, Texas"
  ],
  "job_titles": [
    "President",
    "Deputy District Attorney",
    "Associate Attorney"
  ],
  "biography": "Michael Kraut has practiced law and tried cases for over 30 years and is one of the most highly rated criminal defense attorneys in Los Angeles, with a reputation that reaches well beyond California. Michael established Kraut Law Group Criminal & DUI Lawyers to represent private citizens, professionals, corporate executives, and businesses that are the subject of a criminal inquiry or prosecution…",
  "practice_areas": [
    {
      "name": "Criminal Law",
      "sub_areas": [
        "Criminal Appeals",
        "Drug Crimes",
        "Expungement",
        "Fraud",
        "Gun Crimes"
      ]
    },
    {
      "name": "DUI & DWI",
      "sub_areas": []
    },
    {
      "name": "Domestic Violence",
      "sub_areas": [
        "Domestic Violence Criminal Defense",
        "Domestic Violence Restraining Orders"
      ]
    }
  ],
  "jurisdictions": [
    {
      "jurisdiction": "California",
      "admitted_by": "State Bar of California",
      "bar_number": "167623",
      "admitted_since": 1993
    },
    {
      "jurisdiction": "Texas",
      "admitted_by": "State Bar of Texas",
      "bar_number": "24054869",
      "admitted_since": 2006
    }
  ],
  "offices": [
    {
      "name": "Kraut Law Group Criminal & DUI Lawyers",
      "note": "Meeting Location for Elderly or Disabled Clients",
      "street": "790 East Colorado Boulevard, 9th Floor",
      "city": "Pasadena",
      "region": "CA",
      "postal_code": "91101",
      "phone": "+1 555-0100",
      "latitude": 34.1455104,
      "longitude": -118.1340422,
      "hours": [
        {
          "day": "Monday",
          "hours": "Open 24 hours"
        },
        {
          "day": "Tuesday",
          "hours": "Open 24 hours"
        }
      ]
    },
    {
      "name": "Kraut Law Group Criminal & DUI Lawyers",
      "note": "Meeting Location for Elderly or Disabled Clients",
      "street": "121 W Lexington Dr",
      "city": "Glendale",
      "region": "CA",
      "postal_code": "91203",
      "phone": "+1 555-0100",
      "latitude": 34.1523634,
      "longitude": -118.2561342,
      "hours": [
        {
          "day": "Monday",
          "hours": "Open 24 hours"
        },
        {
          "day": "Tuesday",
          "hours": "Open 24 hours"
        }
      ]
    },
    {
      "name": "Kraut Law Group Criminal & DUI Lawyers",
      "note": "Meeting Location for Elderly or Disabled Clients",
      "street": "2600 West Olive Avenue, 5th Floor",
      "city": "Burbank",
      "region": "CA",
      "postal_code": "91505",
      "phone": "+1 555-0100",
      "latitude": 34.1597964,
      "longitude": -118.3302873,
      "hours": [
        {
          "day": "Monday",
          "hours": "Open 24 hours"
        },
        {
          "day": "Tuesday",
          "hours": "Open 24 hours"
        }
      ]
    }
  ],
  "experience": [
    {
      "title": "President",
      "organization": "Kraut Law Group Criminal & DUI Lawyers, Inc.",
      "years": null,
      "details": "Los Angeles Criminal & DUI Lawyers"
    },
    {
      "title": "Deputy District Attorney",
      "organization": "Los Angeles County District Attorney's Office",
      "years": "1994-2008",
      "details": "Senior trial prosecutor"
    },
    {
      "title": "Associate Attorney",
      "organization": "Lewis D'Amato",
      "years": "1993"
    }
  ],
  "education": [
    {
      "school": "Harvard Law School",
      "degree": null,
      "years": "1992-1993"
    },
    {
      "school": "Case Western Reserve University School of Law",
      "degree": "J.D. (1993)",
      "years": "1990-1992"
    },
    {
      "school": "Cornell University",
      "degree": "B.S. (1988)",
      "years": "1984-1988"
    }
  ],
  "awards": [
    {
      "award": "Super Lawyer",
      "issuer": "Super Lawyers",
      "year": 2027,
      "details": "Selected to Super Lawyers for 2027"
    },
    {
      "award": "Rated 10 out of 10",
      "issuer": "Avvo Top Rated",
      "year": 2026,
      "details": "Avvo Top Rated 10 out of 10 - 2014-2026."
    },
    {
      "award": "Victim's support",
      "issuer": "Justice for Homicide Victims",
      "year": 2006,
      "details": "For successful trial result"
    }
  ],
  "associations": [
    {
      "organization": "National Criminal Defense College",
      "role": "Attorney Member",
      "years": null
    },
    {
      "organization": "Los Angeles County Bar Association",
      "role": "Member",
      "years": null
    },
    {
      "organization": "Beverly Hills Bar Association",
      "role": "Member",
      "years": null
    }
  ],
  "languages": [
    {
      "language": "English",
      "proficiency": "Spoken, Written"
    }
  ],
  "fees": [
    "Free Consultation",
    "Credit Cards Accepted We accept MasterCard, Visa, American Express, and Discover."
  ],
  "video_conferencing": [
    "FaceTime",
    "Skype"
  ],
  "websites": [
    {
      "type": "Website",
      "url": "https://www.losangelescriminallawyer.pro/",
      "description": "Kraut Law Group Criminal & DUI Lawyers, Inc. Website"
    },
    {
      "type": "Website",
      "url": "https://www.losangelescriminallawyer.pro/michael-e-kraut-managing-attorney.html",
      "description": "Michael E. Kraut's Criminal Defense Website Profile"
    },
    {
      "type": "Blog",
      "url": "http://www.losangelescriminaldefenseattorneyblog.com/",
      "description": "Los Angeles Criminal Defense Attorney Blog"
    }
  ],
  "social_profiles": [
    {
      "network": "Facebook",
      "url": "https://www.facebook.com/people/Kraut-Law-Group-Criminal-DUI-Lawyers/100070079852952/"
    },
    {
      "network": "X",
      "url": "https://x.com/LACrimeLawyer"
    },
    {
      "network": "LinkedIn",
      "url": "https://www.linkedin.com/in/michaelkraut/"
    }
  ],
  "badges": [
    "Claimed Lawyer Profile",
    "Offers Video Conferencing",
    "Q&A",
    "LII Platinum",
    "Social Media"
  ],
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
- Other scraper APIs: [1688](https://github.com/dataguru-cc/1688-scraper-api), [Airbnb](https://github.com/dataguru-cc/airbnb-scraper-api), [Alibaba](https://github.com/dataguru-cc/alibaba-scraper-api), [AliExpress](https://github.com/dataguru-cc/aliexpress-scraper-api), [Amazon](https://github.com/dataguru-cc/amazon-scraper-api), [Apple App Store](https://github.com/dataguru-cc/apple-app-store-scraper-api), [arXiv](https://github.com/dataguru-cc/arxiv-scraper-api), [ASOS](https://github.com/dataguru-cc/asos-scraper-api), [Best Buy](https://github.com/dataguru-cc/best-buy-scraper-api), [Booking.com](https://github.com/dataguru-cc/booking-scraper-api), [Brave Search](https://github.com/dataguru-cc/brave-search-scraper-api), [CA State Bar](https://github.com/dataguru-cc/california-state-bar-scraper-api), [Capterra](https://github.com/dataguru-cc/capterra-scraper-api), [CoinGecko](https://github.com/dataguru-cc/coingecko-scraper-api), [CoinMarketCap](https://github.com/dataguru-cc/coinmarketcap-scraper-api), [Companies House](https://github.com/dataguru-cc/companies-house-scraper-api), [Costco](https://github.com/dataguru-cc/costco-scraper-api), [CourtListener](https://github.com/dataguru-cc/courtlistener-scraper-api), [Crunchbase](https://github.com/dataguru-cc/crunchbase-scraper-api), [Direct Macro](https://github.com/dataguru-cc/direct-macro-scraper-api), [Discord](https://github.com/dataguru-cc/discord-scraper-api), [DoorDash](https://github.com/dataguru-cc/doordash-scraper-api), [eBay](https://github.com/dataguru-cc/ebay-scraper-api), [Etsy](https://github.com/dataguru-cc/etsy-scraper-api), [Expedia](https://github.com/dataguru-cc/expedia-scraper-api), [Fiverr](https://github.com/dataguru-cc/fiverr-scraper-api), [FL Attorneys](https://github.com/dataguru-cc/florida-attorneys-scraper-api), [Flipkart](https://github.com/dataguru-cc/flipkart-scraper-api), [GitHub](https://github.com/dataguru-cc/github-scraper-api), [Glassdoor](https://github.com/dataguru-cc/glassdoor-scraper-api), [Google Flights](https://github.com/dataguru-cc/google-flights-scraper-api), [Google Patents](https://github.com/dataguru-cc/google-patents-scraper-api), [Google Play](https://github.com/dataguru-cc/google-play-scraper-api), [Google Scholar](https://github.com/dataguru-cc/google-scholar-scraper-api), [Google Search](https://github.com/dataguru-cc/google-search-scraper-api), [Grubhub](https://github.com/dataguru-cc/grubhub-scraper-api), [Home Depot](https://github.com/dataguru-cc/home-depot-scraper-api), [Hotels.com](https://github.com/dataguru-cc/hotels-com-scraper-api), [Instagram](https://github.com/dataguru-cc/instagram-scraper-api), [Investing.com](https://github.com/dataguru-cc/investing-com-scraper-api), [Kayak](https://github.com/dataguru-cc/kayak-scraper-api), [Kick](https://github.com/dataguru-cc/kick-scraper-api), [Lazada](https://github.com/dataguru-cc/lazada-scraper-api), [LinkedIn](https://github.com/dataguru-cc/linkedin-scraper-api), [MarketWatch](https://github.com/dataguru-cc/marketwatch-scraper-api), [Mercado Libre](https://github.com/dataguru-cc/mercado-libre-scraper-api), [Monster](https://github.com/dataguru-cc/monster-scraper-api), [NY Attorneys](https://github.com/dataguru-cc/new-york-attorneys-scraper-api), [OpenCorporates](https://github.com/dataguru-cc/opencorporates-scraper-api), [OpenTable](https://github.com/dataguru-cc/opentable-scraper-api), [PACER](https://github.com/dataguru-cc/pacer-scraper-api), [Pennsylvania Attorneys](https://github.com/dataguru-cc/pennsylvania-attorneys-scraper-api), [PitchBook](https://github.com/dataguru-cc/pitchbook-scraper-api), [Product Hunt](https://github.com/dataguru-cc/product-hunt-scraper-api), [PubMed](https://github.com/dataguru-cc/pubmed-scraper-api), [Reddit](https://github.com/dataguru-cc/reddit-scraper-api), [Redfin](https://github.com/dataguru-cc/redfin-scraper-api), [Resy](https://github.com/dataguru-cc/resy-scraper-api), [Rightmove](https://github.com/dataguru-cc/rightmove-scraper-api), [SEC EDGAR](https://github.com/dataguru-cc/sec-edgar-scraper-api), [Seeking Alpha](https://github.com/dataguru-cc/seeking-alpha-scraper-api), [SHEIN](https://github.com/dataguru-cc/shein-scraper-api), [Shopee](https://github.com/dataguru-cc/shopee-scraper-api), [Skyscanner](https://github.com/dataguru-cc/skyscanner-scraper-api), [Stack Overflow](https://github.com/dataguru-cc/stack-overflow-scraper-api), [State Bar of Texas](https://github.com/dataguru-cc/state-bar-of-texas-scraper-api), [Taobao](https://github.com/dataguru-cc/taobao-scraper-api), [Target](https://github.com/dataguru-cc/target-scraper-api), [TikTok](https://github.com/dataguru-cc/tiktok-scraper-api), [TradingView](https://github.com/dataguru-cc/tradingview-scraper-api), [TripAdvisor](https://github.com/dataguru-cc/tripadvisor-scraper-api), [Trulia](https://github.com/dataguru-cc/trulia-scraper-api), [TrustRadius](https://github.com/dataguru-cc/trustradius-scraper-api), [Twitch](https://github.com/dataguru-cc/twitch-scraper-api), [Uber Eats](https://github.com/dataguru-cc/uber-eats-scraper-api), [Upwork](https://github.com/dataguru-cc/upwork-scraper-api), [USPTO](https://github.com/dataguru-cc/uspto-scraper-api), [Vrbo](https://github.com/dataguru-cc/vrbo-scraper-api), [Walmart](https://github.com/dataguru-cc/walmart-scraper-api), [Wayfair](https://github.com/dataguru-cc/wayfair-scraper-api), [WIPO](https://github.com/dataguru-cc/wipo-scraper-api), [X (Twitter)](https://github.com/dataguru-cc/twitter-scraper-api), [Yahoo Finance](https://github.com/dataguru-cc/yahoo-finance-scraper-api), [Yelp](https://github.com/dataguru-cc/yelp-scraper-api), [YouTube](https://github.com/dataguru-cc/youtube-scraper-api), [Zillow](https://github.com/dataguru-cc/zillow-scraper-api), [ZoomInfo](https://github.com/dataguru-cc/zoominfo-scraper-api), [Zoopla](https://github.com/dataguru-cc/zoopla-scraper-api)

## License

The example code is MIT licensed. Use of the DataGuru API is subject to the [terms of service](https://dataguru.cc/terms/).
