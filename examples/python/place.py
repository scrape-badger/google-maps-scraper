"""Get place details with the ScrapeBadger Google Maps Scraper API.

Run:  SCRAPEBADGER_API_KEY=your_key python examples/python/place.py
Docs: https://docs.scrapebadger.com/api-reference/google/google-maps/get-place-details
"""

import json
import os

import requests

API_KEY = os.environ["SCRAPEBADGER_API_KEY"]

response = requests.get(
    "https://scrapebadger.com/v1/google/maps/place",
    headers={"X-API-Key": API_KEY},
    params={
        "place_id": "ChIJCar0f49ZwokR6ozLV-dHNTE",
    },
    timeout=120,
)
response.raise_for_status()
print(json.dumps(response.json(), indent=2, ensure_ascii=False))
