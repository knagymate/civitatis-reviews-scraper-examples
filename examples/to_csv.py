"""Save a dataset as CSV or Excel.

python to_csv.py <dataset ID> results.csv
python to_csv.py <dataset ID> results.xlsx
"""

import csv
import json
import os
import sys

from apify_client import ApifyClient


def flatten(value, prefix=""):
    """Turn nested objects into dotted columns. Lists stay in one cell as JSON."""
    row = {}
    for key, item in value.items():
        if isinstance(item, dict):
            row.update(flatten(item, f"{prefix}{key}."))
        else:
            row[prefix + key] = json.dumps(item, ensure_ascii=False) if isinstance(item, list) else item
    return row


dataset_id, path = sys.argv[1:3]
client = ApifyClient(os.environ["APIFY_TOKEN"])
rows = [flatten(item) for item in client.dataset(dataset_id).iterate_items()]
columns = list(dict.fromkeys(column for row in rows for column in row))

if path.endswith(".xlsx"):
    from openpyxl import Workbook

    workbook = Workbook()
    workbook.active.append(columns)
    for row in rows:
        workbook.active.append([row.get(column) for column in columns])
    workbook.save(path)
else:
    with open(path, "w", newline="", encoding="utf-8-sig") as file:
        writer = csv.DictWriter(file, columns)
        writer.writeheader()
        writer.writerows(rows)

print(f"{len(rows)} rows saved to {path}")
