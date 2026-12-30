# The json import is needed to save the files and requests is used to get info from the API websites
import json
import requests

#The BIN_URL is for the Skyblock Auction House's Buy It Now (BIN) information which shows the prices for an item to be purchased instantly
# The BAZAAR_URL is for Skyblock's Bazaar which has the features of buying instantly, selling instantly, making buy orders and making sell orders
# Buy orders are filled by items sold instantly and Sell orders are filled by items purchased instantly
BIN_URL = "https://api.skyah.net/v1/lowest-bin.json"
BAZAAR_URL = "https://api.hypixel.net/v2/skyblock/bazaar"
# The first thing I had done was use requests.get(BIN_URL) directly look through the skyah.net website
# and then I moved in this function to download the data: 
def download_data(url):
    r = requests.get(url, timeout = 30)
    r.raise_for_status()
    bin_data = r.json()
    return bin_data

bin_data = download_data(BIN_URL)
print(type(bin_data))
# This returned <class 'dict'> which told me that bin_data was a python dictionary
#Then I looked at the keys in the dictionary with 
key_views = bin_data.keys()
print(key_views)
# This returned dict_keys(['updated', 'next_update', 'data_updated', 'source', 'docs', 'items'])
# The important outputs here were 'data_updated' which I later used as the names for my json files which contained the BIN data and 'items'
# 'items' are the items whose prices we are looking at
# This was to look through the first 4 of the keys in the dictionary of bin_data, 
# the count was only 4 because of the output wanting to save space and try to make it readable
count = 0
for key, value in bin_data.items():
    print(f"{key}: {value}")
    count +=1
    if count == 4:
        break
# I then wanted to test some syntax and see how the website worked so I did:
items = bin_data["items"]
item_views = items.keys()
print(item_views)
# I thought that printing item_views would show the prices but it listed out all the items, 
# from there I knew that i would have to see the keys for the item views to see if there were prices there
overflux_capacitor = items["OVERFLUX_CAPACITOR"]
flux = overflux_capacitor.keys()
print(flux)

flux_price1 = overflux_capacitor["lowest_bin"]
flux_price2 = overflux_capacitor["clean_lowest_bin"]
print(flux_price1)
print(flux_price2)

test_flux_price = bin_data["items"]["OVERFLUX_CAPACITOR"]["lowest_bin"]
print(f"Test Overflux Price: {test_flux_price}")
# Wanted to make sure my syntax was correct and that flux_price1 and test_flux_price would print the same thing. 
# I also wanted to see if lowest_bin and clean_lowest_bin were the same value and in this instance they were but overall they are not always the same

# Then to save the data I used this function which saves the data and then added it to a test file
def save_data(data, file_name):
    with open(file_name, 'w') as f:
        json.dump(data, f)

times = bin_data["data_updated"]
print(times)
file_name = f"data/raw/test_bin/{times}.json"
save_data(bin_data, file_name)




