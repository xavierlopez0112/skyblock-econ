import json
import requests
import time
from datetime import datetime
import gzip
BIN_URL = "https://api.skyah.net/v1/lowest-bin.json"
BAZAAR_URL = "https://api.hypixel.net/v2/skyblock/bazaar"
def download_data(url):
    r = requests.get(url, timeout = 30)
    r.raise_for_status()
    bin_data = r.json()
    return bin_data

def save_data(data, file_name):
    with gzip.open(file_name, 'wt') as f:
        json.dump(data, f)

# For the Bazaar I only need the books the DA sells which are: (Sharpness VI) (Giant Killer VI) (Protection VI) (Growth VI) (Power VI) (Vicious V) 
DA_Books = ["ENCHANTMENT_SHARPNESS_6", 
            "ENCHANTMENT_GIANT_KILLER_6",
            "ENCHANTMENT_PROTECTION_6",
            "ENCHANTMENT_GROWTH_6",
            "ENCHANTMENT_POWER_6",
            "ENCHANTMENT_VICIOUS_5"]
def get_books(bazaar_data):
    products = bazaar_data["products"]
    books = {}
    for name in DA_Books:
        offers = products[name]["buy_summary"]
        insta_buy = offers[0]["pricePerUnit"] if offers else None
        orders = products[name]["sell_summary"]
        insta_sell = orders[0]["pricePerUnit"] if orders else None
        books[name] = {"insta_buy": insta_buy, "insta_sell": insta_sell}
    return books


while True:
    started = time.time()
    try:
        bin_data = download_data(BIN_URL)
        times = bin_data["data_updated"]
        print(times)
        bin_file = f"data/raw/lowest_bin/{times}.json.gz"
        save_data(bin_data, bin_file)

    except Exception as e:
        print(f"Error collecting BIN data: {e}")
    minute = datetime.now().minute
    if minute >= 54 or minute <=4:
        try:
            bazaar_data = download_data(BAZAAR_URL)
            books = get_books(bazaar_data)
            times = bazaar_data["lastUpdated"] // 1000
            print(times)
            book_file = f"data/raw/da_books/{times}.json.gz"
            save_data(books, book_file)
        except Exception as e:
            print(f"Error collecting Bazaar Data: {e}")
    time.sleep(max(1, 60 - (time.time() - started)))
