"""Get place photos with the ScrapeBadger Google Maps Scraper API.

Run:  SCRAPEBADGER_API_KEY=your_key python examples/python/photos.py
Docs: https://docs.scrapebadger.com/api-reference/google/google-maps/get-place-photos
"""

import json
import os

import requests

API_KEY = os.environ["SCRAPEBADGER_API_KEY"]

response = requests.get(
    "https://scrapebadger.com/v1/google/maps/photos",
    headers={"X-API-Key": API_KEY},
    params={
        "data_id": "0x89c2598f7ff4aa09:0x313547e757cb8cea",
    },
    timeout=120,
)
response.raise_for_status()
print(json.dumps(response.json(), indent=2, ensure_ascii=False))
