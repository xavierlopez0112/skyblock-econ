import json
import requests
import time
BIN_URL = "https://api.skyah.net/v1/lowest-bin.json"
BAZAAR_URL = "https://api.hypixel.net/v2/skyblock/bazaar"
def download_data(url):
    r = requests.get(url, timeout = 30)
    r.raise_for_status()
    bin_data = r.json()
    return bin_data

def save_data(data, file_name):
    with open(file_name, 'w') as f:
        json.dump(data, f)
while True:
    try:
        bin_data = download_data(BIN_URL)
        times = bin_data["data_updated"]
        print(times)
        file_name = f"data/raw/test_bin/{times}.json"
        save_data(bin_data, file_name)
    except Exception as e:
        print(f"Error collecting data: {e}")
    time.sleep(60)