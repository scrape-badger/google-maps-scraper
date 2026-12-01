#!/usr/bin/env bash
# Search places with the ScrapeBadger Google Maps Scraper API.
# Run:  SCRAPEBADGER_API_KEY=your_key bash examples/curl/search.sh
# Docs: https://docs.scrapebadger.com/api-reference/google/google-maps/search-google-maps-places

curl -sS --max-time 120 -G "https://scrapebadger.com/v1/google/maps/search" \
  -H "X-API-Key: $SCRAPEBADGER_API_KEY" \
  --data-urlencode 'q=pizza in New York'
