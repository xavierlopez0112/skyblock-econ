import pandas as pd
import matplotlib.pyplot as plt
import json
import gzip
from datetime import datetime
import matplotlib.dates as mdates

with gzip.open("data/raw/lowest_bin/1798684763.json.gz", "rt") as f:
    snapshot = json.load(f)
#print(snapshot)
snapshot_keys = snapshot.keys()
print(f"Snapshot Keys: {snapshot_keys}")
snapshot_items = snapshot["items"]
print(f"Amount of items: {len(snapshot_items)}")

test_item_name = "ZOMBIE_SOLDIER_HELMET"
test_item = snapshot["items"][test_item_name]
test_item_price = test_item["lowest_bin"]
print(f"Test Item's Price: {test_item_price}")

fig, ax = plt.subplots(figsize = (8, 10))
bars = ax.bar(test_item_name, test_item_price, color = "green")

ax.set_ylabel("BIN Price")
#plt.show()

# I have the price of one item at one time and I want to look through at the price for that item at all the times
# So I will have to use Path from pathlib to get a list of the files and then loop through it
from pathlib import Path
files = sorted(Path("data/raw/lowest_bin").glob("*.json.gz"))
# Here, sorted is to have them in order from oldest to newest,
# Path points to the folder lowest_bin which has the data in it
# .glob("*.json.gz") returns the list of data inside that folder

print(f"Number of files: {len(files)}")
print(f"Newest File: {files[-1]}")
print(f"Oldest File: {files[0]}")

# The outputs I get here are 
# Number of files: 11251
# Newest File: data\raw\lowest_bin\1798690263.json.gz
# Oldest File: data\raw\lowest_bin\1798003760.json.gz

times = []
prices = []
for file in files[-30:]:
    with gzip.open(file, 'rt') as f:
        snapshot=json.load(f)
        if test_item_name in snapshot["items"]:
            times.append(datetime.fromtimestamp(snapshot["data_updated"]))
            prices.append(snapshot["items"][test_item_name]["lowest_bin"])


print(len(prices))
print(len(times))
fig, ax = plt.subplots(figsize=(10,6))
ax.plot(times,prices, drawstyle = "steps-post")
ax.set_title("Lowest BIN price of Zombie Soldier Helmet, Dec 30")
ax.set_ylabel("Lowest BIN price (coins)")
ax.set_xlabel("Time (EST)")
ax.yaxis.set_major_formatter("{x:,.0f}")
ax.xaxis.set_major_formatter(mdates.DateFormatter("%I:%M %p"))
plt.show()

