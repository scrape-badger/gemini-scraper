"""Ask Gemini a question with the ScrapeBadger Gemini Scraper API.

Run:  SCRAPEBADGER_API_KEY=your_key python examples/python/ask.py
Docs: https://docs.scrapebadger.com/api-reference/endpoint/gemini/ask
"""

import json
import os

import requests

API_KEY = os.environ["SCRAPEBADGER_API_KEY"]

response = requests.get(
    "https://scrapebadger.com/v1/gemini/ask",
    headers={"X-API-Key": API_KEY},
    params={
        "prompt": "What are the best noise cancelling headphones in 2026?",
        "country": "US",
    },
    timeout=180,
)
response.raise_for_status()
print(json.dumps(response.json(), indent=2, ensure_ascii=False))
