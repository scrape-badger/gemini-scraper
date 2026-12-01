#!/usr/bin/env bash
# Measure brand visibility in an answer with the ScrapeBadger Gemini Scraper API.
# Run:  SCRAPEBADGER_API_KEY=your_key bash examples/curl/brand-visibility.sh
# Docs: https://docs.scrapebadger.com/api-reference/endpoint/gemini/brand-visibility

curl -sS --max-time 180 -G "https://scrapebadger.com/v1/gemini/brand-visibility" \
  -H "X-API-Key: $SCRAPEBADGER_API_KEY" \
  --data-urlencode 'prompt=What are the best noise cancelling headphones in 2026?' \
  --data-urlencode 'brand=Sony' \
  --data-urlencode 'domain=sony.com' \
  --data-urlencode 'competitors=Bose,Apple,Sennheiser' \
  --data-urlencode 'country=US'
