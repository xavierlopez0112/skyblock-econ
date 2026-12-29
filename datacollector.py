import json
import requests
import pandas as pd

BIN_URL = "https://api.skyah.net/v1/lowest-bin.json"
BAZAAR_URL = "https://api.hypixel.net/v2/skyblock/bazaar"
def download_data(url):
    r = requests.get(url, timeout = 30)
    r.raise_for_status()
    bin_data = r.json()
    return bin_data

bin_data = download_data(BIN_URL)


def save_data(data, file_name):
    with open(file_name, 'w') as f:
        json.dump(data, f)

times = bin_data["data_updated"]
print(times)
file_name = f"data/raw/test_bin/{times}.json"
save_data(bin_data, file_name)


key_views = bin_data.keys()
items = bin_data["items"]
item_views = items.keys()
#print(item_views)

overflux_capacitor = items["OVERFLUX_CAPACITOR"]
flux = overflux_capacitor.keys()
#print(flux)
#print(key_views)
flux_price1 = overflux_capacitor["lowest_bin"]
flux_price2 = overflux_capacitor["clean_lowest_bin"]
#print(flux_price1)
#print(flux_price2)

test_flux_price = bin_data["items"]["OVERFLUX_CAPACITOR"]["lowest_bin"]
#print(f"Test Overflux Price: {test_flux_price}")

count = 0
for key, value in bin_data.items():
    #print(f"{key}: {value}")
    count +=1
    if count == 4:
        break
#print(type(bin_data))
