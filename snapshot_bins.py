# Written by Claude (AI). Used to collect data from Dec 23 to Dec 30, 2026, then replaced by my own datacollector.py
"""Saves the cheapest Buy It Now price of every SkyBlock item, once a minute.

Start:  python snapshot_bins.py
Stop:   Ctrl+C  (safe to restart any time)

Files go in data/raw/ next to this script:
  lowest_bin/<time>.json.gz    Auction House prices, all day (Data by SkyAH, skyah.net)
  bazaar_books/<time>.json.gz  Bazaar book prices, only around Dark Auctions (:54 to :04)
"""
import gzip
import json
import time
from datetime import datetime
from pathlib import Path

import requests

RAW = Path(__file__).resolve().parent / "data" / "raw"
HEADERS = {"User-Agent": "skyblock-bidders-curse-research/1.0"}
BIN_URL = "https://api.skyah.net/v1/lowest-bin.json"
BAZAAR_URL = "https://api.hypixel.net/v2/skyblock/bazaar"


def download(url):
    r = requests.get(url, headers=HEADERS, timeout=30)
    r.raise_for_status()
    return r.json()


def save(folder, stamp, data):
    path = RAW / folder / f"{stamp}.json.gz"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(gzip.compress(json.dumps(data).encode("utf-8")))


def save_bins():
    data = download(BIN_URL)
    save("lowest_bin", data["data_updated"], data)
    return len(data["items"])


def save_books():
    data = download(BAZAAR_URL)
    books = {}
    for name, product in data["products"].items():
        if name.startswith("ENCHANTMENT_"):
            offers = product["buy_summary"]    # people selling: what you pay to insta-buy
            orders = product["sell_summary"]   # people buying: what you get for insta-selling
            books[name] = {
                "insta_buy": offers[0]["pricePerUnit"] if offers else None,
                "insta_sell": orders[0]["pricePerUnit"] if orders else None,
            }
    stamp = data["lastUpdated"] // 1000
    save("bazaar_books", stamp, {"data_updated": stamp, "items": books})
    return len(books)


def main():
    print("Saving to", RAW, "- press Ctrl+C to stop")
    while True:
        started = time.time()
        now = datetime.now()
        jobs = [("items", save_bins)]
        if now.minute >= 54 or now.minute <= 4:
            jobs.append(("books", save_books))
        for label, job in jobs:
            try:
                print(f"{now:%Y-%m-%d %H:%M:%S}  saved {job()} {label}")
            except Exception as e:
                print(f"{now:%Y-%m-%d %H:%M:%S}  {label} ERROR: {e}")
        time.sleep(max(1, 60 - (time.time() - started)))


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("Stopped.")
