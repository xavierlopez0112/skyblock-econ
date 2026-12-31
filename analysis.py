import pandas as pd
import matplotlib.pyplot as plt
import json
import gzip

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
plt.show()