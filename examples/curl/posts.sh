#!/usr/bin/env bash
# Get business posts with the ScrapeBadger Google Maps Scraper API.
# Run:  SCRAPEBADGER_API_KEY=your_key bash examples/curl/posts.sh
# Docs: https://docs.scrapebadger.com/api-reference/google/google-maps/get-business-posts

curl -sS --max-time 120 -G "https://scrapebadger.com/v1/google/maps/posts" \
  -H "X-API-Key: $SCRAPEBADGER_API_KEY" \
  --data-urlencode 'data_id=0x89c259aad34ec6ed:0x5ed74ccd09df1cd1'
