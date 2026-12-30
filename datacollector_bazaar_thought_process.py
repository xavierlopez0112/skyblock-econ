# For this, I am only interested in enchanted books and only a few in specific because they are from the Dark Auction
#(Sharpness VI)
#(Giant Killer VI)
#(Protection VI)
#(Growth VI)
#(Power VI)
#(Vicious V) 
import requests
import time
BIN_URL = "https://api.skyah.net/v1/lowest-bin.json"
BAZAAR_URL = "https://api.hypixel.net/v2/skyblock/bazaar"
def download_data(url):
    r = requests.get(url, timeout = 30)
    r.raise_for_status()
    bin_data = r.json()
    return bin_data
# First thing I am doing
bazaar_data = download_data(BAZAAR_URL)
bazaar_keys = bazaar_data.keys()
print(bazaar_keys)

# Want to figure out what these keys are
success = bazaar_data["success"]
lastUpdated = bazaar_data["lastUpdated"]
products = bazaar_data["products"]
print(f"success: {success}")
#print(f"lastUpdated: {lastUpdated}")
#print(f"products: {products}")

# Success returned true, lastUpdated was the same as the Bin_Data where it returns a number which is the time
# products returned a list of an item, its product id, and sell summary which included amount, price per unit, orders, sell prices, buy price etc

#Using this line, I get that there are 3 numbers in this object which matches what was printed: 
print(len(bazaar_data))

# Testing using a specific enchant book - Growth VI
growth_vi = bazaar_data["products"]["ENCHANTMENT_GROWTH_6"]
book_info = growth_vi.keys()
print(book_info)
sell = growth_vi["sell_summary"]
buy = growth_vi["buy_summary"]
#print(f"Sell Summary: {sell}")
print(f"Buy Summary: {buy}")

# The Sell Summary gives the amount, pricePerUnit, and orders and there are multiple dictionaries
# An example of this is {'amount': 1, 'pricePerUnit': 2617220.5, 'orders': 1}, {'amount': 1, 'pricePerUnit': 2617220.2, 'orders': 1}
# The Buy Summary gives the same
# An example here is {'amount': 1, 'pricePerUnit': 3118231.2, 'orders': 1}, {'amount': 1, 'pricePerUnit': 3118232.1, 'orders': 1}
# So out of this I get that the sell summary is the Insta Sell / Buy Orders and the buy summary is the Insta Buy / Sell Orders