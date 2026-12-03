#!/usr/bin/env python3
"""Free Google Maps scraper: a Google Maps search to a lead list (CSV or JSON).

    pip install -r requirements.txt
    export SCRAPEBADGER_API_KEY="your_api_key"   # 1,000 free credits: https://scrapebadger.com/auth/signup?utm_source=github&utm_medium=referral&utm_campaign=repos&utm_content=google-maps-scraper
    python scrape.py "coffee shops in Austin, TX" --out leads.csv

One row per place: name, category, rating, review count, phone, website, address,
coordinates, opening state and the Google Maps link. Runs on the ScrapeBadger Google Maps
Scraper API (https://scrapebadger.com/google-scraper-api/maps?utm_source=github&utm_medium=referral&utm_campaign=repos&utm_content=google-maps-scraper), one request per page of
20 places.
"""

from __future__ import annotations

import argparse
import asyncio
import csv
import json
import os
import sys
from pathlib import Path
from typing import Any

from scrapebadger import (
    AuthenticationError,
    InsufficientCreditsError,
    ScrapeBadger,
    ScrapeBadgerError,
)

PAGE_SIZE = 20

COLUMNS = [
    "rank",
    "name",
    "category",
    "rating",
    "reviews_count",
    "price_level",
    "phone",
    "website",
    "address",
    "latitude",
    "longitude",
    "open_state",
    "place_id",
    "google_maps_url",
]


def parse_args() -> argparse.Namespace:
    p = argparse.ArgumentParser(
        description="Scrape a Google Maps search to a lead list (CSV or JSON).",
        epilog='Example: python scrape.py "coffee shops in Austin, TX" --out leads.csv',
    )
    p.add_argument("query", help='what and where, e.g. "dentists in Leeds"')
    p.add_argument(
        "--pages", type=int, default=1, help=f"pages of {PAGE_SIZE} places to fetch (default 1)"
    )
    p.add_argument(
        "--ll",
        help='search around a point instead of the place named in the query: "@lat,lng,zoomz", '
        'e.g. "@30.2672,-97.7431,14z"',
    )
    p.add_argument("--gl", default="us", help="country code for results (default us)")
    p.add_argument("--hl", default="en", help="language code for results (default en)")
    p.add_argument("--min-rating", type=float, help="keep places rated at least this, e.g. 4.5")
    p.add_argument(
        "--with-website", action="store_true", help="keep only places that list a website"
    )
    p.add_argument(
        "--with-phone", action="store_true", help="keep only places that list a phone number"
    )
    p.add_argument(
        "--out", default="leads.csv", help="output file, .csv or .json (default leads.csv)"
    )
    return p.parse_args()


def coordinate(value: Any) -> float | None:
    return round(value, 7) if isinstance(value, (int, float)) else None


def street_address(place: dict[str, Any]) -> str | None:
    """The address without the place name Google puts in front of it."""
    address, name = place.get("address"), place.get("title")
    if address and name and address.startswith(name + ", "):
        return address[len(name) + 2 :]
    return address


def row(place: dict[str, Any]) -> dict[str, Any]:
    gps = place.get("gps_coordinates") or {}
    return {
        "rank": place.get("rank"),
        "name": place.get("title"),
        "category": place.get("type"),
        "rating": place.get("rating"),
        "reviews_count": place.get("reviews_count"),
        "price_level": place.get("price_level"),
        "phone": place.get("phone"),
        "website": place.get("website"),
        "address": street_address(place),
        "latitude": coordinate(gps.get("lat")),
        "longitude": coordinate(gps.get("lng")),
        "open_state": place.get("open_state"),
        "place_id": place.get("place_id"),
        "google_maps_url": place.get("google_maps_url"),
    }


def keep(args: argparse.Namespace, r: dict[str, Any]) -> bool:
    if args.min_rating is not None and (r["rating"] or 0) < args.min_rating:
        return False
    if args.with_website and not r["website"]:
        return False
    if args.with_phone and not r["phone"]:
        return False
    return True


async def scrape(args: argparse.Namespace, api_key: str) -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    seen: set[str] = set()
    async with ScrapeBadger(api_key=api_key) as client:
        for page in range(args.pages):
            data = await client.google.maps.search(
                args.query, ll=args.ll, gl=args.gl, hl=args.hl, start=page * PAGE_SIZE
            )
            places = data.get("results") or []
            new = 0
            for place in places:
                key = place.get("place_id") or place.get("data_cid") or place.get("title")
                if key in seen:
                    continue
                seen.add(key)
                new += 1
                r = row(place)
                if keep(args, r):
                    rows.append(r)
            print(f"page {page + 1}: {new} new places", file=sys.stderr)
            # Stop when Google has nothing more for this search.
            if not new or len(places) < PAGE_SIZE:
                break
    return rows


def save(rows: list[dict[str, Any]], out: Path) -> None:
    if out.suffix.lower() == ".json":
        out.write_text(json.dumps(rows, indent=2, ensure_ascii=False) + "\n")
        return
    with out.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=COLUMNS)
        writer.writeheader()
        writer.writerows(rows)


def main() -> int:
    args = parse_args()
    api_key = os.environ.get("SCRAPEBADGER_API_KEY")
    if not api_key:
        print(
            "Set SCRAPEBADGER_API_KEY first. Get a free key (1,000 credits, no card) at "
            "https://scrapebadger.com/auth/signup?utm_source=github&utm_medium=referral&utm_campaign=repos&utm_content=google-maps-scraper",
            file=sys.stderr,
        )
        return 2
    try:
        rows = asyncio.run(scrape(args, api_key))
    except AuthenticationError:
        print("The API key was not accepted. Check SCRAPEBADGER_API_KEY.", file=sys.stderr)
        return 1
    except InsufficientCreditsError:
        print("Out of credits. Top up at https://scrapebadger.com/pricing?utm_source=github&utm_medium=referral&utm_campaign=repos&utm_content=google-maps-scraper", file=sys.stderr)
        return 1
    except ScrapeBadgerError as exc:
        print(f"The request failed: {exc}", file=sys.stderr)
        return 1
    out = Path(args.out)
    save(rows, out)
    print(f"Saved {len(rows)} places to {out}", file=sys.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(main())
