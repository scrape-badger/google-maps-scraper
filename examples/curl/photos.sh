#!/usr/bin/env bash
# Get place photos with the ScrapeBadger Google Maps Scraper API.
# Run:  SCRAPEBADGER_API_KEY=your_key bash examples/curl/photos.sh
# Docs: https://docs.scrapebadger.com/api-reference/google/google-maps/get-place-photos

curl -sS --max-time 120 -G "https://scrapebadger.com/v1/google/maps/photos" \
  -H "X-API-Key: $SCRAPEBADGER_API_KEY" \
  --data-urlencode 'data_id=0x89c2598f7ff4aa09:0x313547e757cb8cea'
