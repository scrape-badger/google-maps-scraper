"""Get place reviews with the ScrapeBadger Google Maps Scraper API.

Run:  SCRAPEBADGER_API_KEY=your_key python examples/python/reviews.py
Docs: https://docs.scrapebadger.com/api-reference/google/google-maps/get-place-reviews
"""

import json
import os

import requests

API_KEY = os.environ["SCRAPEBADGER_API_KEY"]

response = requests.get(
    "https://scrapebadger.com/v1/google/maps/reviews",
    headers={"X-API-Key": API_KEY},
    params={
        "data_id": "0x89c2598f7ff4aa09:0x313547e757cb8cea",
        "sort_by": "newestFirst",
    },
    timeout=120,
)
response.raise_for_status()
print(json.dumps(response.json(), indent=2, ensure_ascii=False))
