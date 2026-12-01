#!/usr/bin/env bash
# Get place details with the ScrapeBadger Google Maps Scraper API.
# Run:  SCRAPEBADGER_API_KEY=your_key bash examples/curl/place.sh
# Docs: https://docs.scrapebadger.com/api-reference/google/google-maps/get-place-details

curl -sS --max-time 120 -G "https://scrapebadger.com/v1/google/maps/place" \
  -H "X-API-Key: $SCRAPEBADGER_API_KEY" \
  --data-urlencode 'place_id=ChIJCar0f49ZwokR6ozLV-dHNTE'
