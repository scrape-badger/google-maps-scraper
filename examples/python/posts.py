"""Get business posts with the ScrapeBadger Google Maps Scraper API.

Run:  SCRAPEBADGER_API_KEY=your_key python examples/python/posts.py
Docs: https://docs.scrapebadger.com/api-reference/google/google-maps/get-business-posts
"""

import json
import os

import requests

API_KEY = os.environ["SCRAPEBADGER_API_KEY"]

response = requests.get(
    "https://scrapebadger.com/v1/google/maps/posts",
    headers={"X-API-Key": API_KEY},
    params={
        "data_id": "0x89c259aad34ec6ed:0x5ed74ccd09df1cd1",
    },
    timeout=120,
)
response.raise_for_status()
print(json.dumps(response.json(), indent=2, ensure_ascii=False))
