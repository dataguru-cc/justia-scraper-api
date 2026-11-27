"""Justia scraper API: DataGuru Python SDK example.

Runs DataGuru's Justia APIs and prints the JSON they return:
  - Justia Lawyer Search: $0.0012 per successful request ($1.20 per 1,000)
  - Justia Lawyer Details: $0.0022 per successful request ($2.20 per 1,000)

Setup:
    pip install -r requirements.txt
    export DATAGURU_API_KEY="your key"   # free credit at https://dashboard.dataguru.cc

Run:
    python examples/sdk_example.py            # every API below
    python examples/sdk_example.py justia-lawyer-search
"""
import json
import re
import sys
from pathlib import Path

from dataguru import DataGuru, DataGuruError


def first_url(data, pattern):
    """The first URL in an API response that matches pattern."""
    match = re.search(pattern, json.dumps(data))
    if not match:
        raise DataGuruError("No matching URL in the search results; try another search.")
    return match.group(0)


def justia_lawyer_search(dg):
    """Justia Lawyer Search: Search Justia's US lawyer directory by state, city and practice area and get up to 40 lawyers per page with firms, phone numbers, addresses, ratings, experience, practice areas and law schools."""
    return dg.call(
        "justia-lawyer-search",
        state="CA",
    )


def justia_lawyer_details(dg):
    """Justia Lawyer Details. Finds a URL with Justia Lawyer Search first (both calls are billed)."""
    results = justia_lawyer_search(dg)
    url = first_url(results, r"https://lawyers\.justia\.com/lawyer/[\w%./?=&~-]+")
    return dg.call("justia-lawyer-details", profile_url=url)


EXAMPLES = {
    "justia-lawyer-search": justia_lawyer_search,
    "justia-lawyer-details": justia_lawyer_details,
}
DEFAULT = ['justia-lawyer-search', 'justia-lawyer-details']


def main(names):
    out = Path("output")
    out.mkdir(exist_ok=True)
    with DataGuru() as dg:  # reads DATAGURU_API_KEY
        for name in names:
            data = EXAMPLES[name](dg)
            (out / f"{name}.json").write_text(json.dumps(data, indent=2, ensure_ascii=False))
            print(f"{name}: saved output/{name}.json")
            print(json.dumps(data, indent=2, ensure_ascii=False)[:1500])


if __name__ == "__main__":
    names = sys.argv[1:] or DEFAULT
    unknown = [n for n in names if n not in EXAMPLES]
    if unknown:
        sys.exit(f"Unknown API {unknown}. Choose from: {', '.join(EXAMPLES)}")
    try:
        main(names)
    except DataGuruError as error:
        sys.exit(f"DataGuru error: {error}")
