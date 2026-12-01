"""Measure brand visibility in an answer with the ScrapeBadger Gemini Scraper API.

Run:  SCRAPEBADGER_API_KEY=your_key python examples/python/brand-visibility.py
Docs: https://docs.scrapebadger.com/api-reference/endpoint/gemini/brand-visibility
"""

import json
import os

import requests

API_KEY = os.environ["SCRAPEBADGER_API_KEY"]

response = requests.get(
    "https://scrapebadger.com/v1/gemini/brand-visibility",
    headers={"X-API-Key": API_KEY},
    params={
        "prompt": "What are the best noise cancelling headphones in 2026?",
        "brand": "Sony",
        "domain": "sony.com",
        "competitors": "Bose,Apple,Sennheiser",
        "country": "US",
    },
    timeout=180,
)
response.raise_for_status()
print(json.dumps(response.json(), indent=2, ensure_ascii=False))
