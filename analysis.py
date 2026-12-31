import pandas as pd
import matplotlib.pyplot as plt
import json
import gzip
from datetime import datetime
import matplotlib.dates as mdates
from pathlib import Path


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


files = sorted(Path("data/raw/lowest_bin").glob("*.json.gz"))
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