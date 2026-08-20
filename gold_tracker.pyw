import csv
from datetime import datetime
import os
import time
import requests

URL = "https://www.kuveytturk.com.tr/ck0d84?B83A1EF44DD940F2FEC85646BDB25EA0"
DATA_DIR = "./data"
FILE_PATH = os.path.join(DATA_DIR, "xau.csv")

FIELDNAMES = [
    "timestamp",
    "source",
    "currency_pair",
    "buying",
    "selling",
    "unit",
    "change_rate",
    "change_rate_direction",
]

# Ensure data directory exists
os.makedirs(DATA_DIR, exist_ok=True)

# Write header once if the file does not exist or is empty
if not os.path.exists(FILE_PATH) or os.path.getsize(FILE_PATH) == 0:
    with open(FILE_PATH, "w", newline="", encoding="utf-8") as csv_file:
        writer = csv.DictWriter(csv_file, fieldnames=FIELDNAMES)
        writer.writeheader()

# Reuse connection session
session = requests.Session()
last_buying_price = None

while True:
    try:
        response = session.get(URL, timeout=10)
        response.raise_for_status()
        rates = response.json()

        # Find the gold entry
        gold_entry = next((d for d in rates if "ALT" in d.get("Title", "")), None)

        if gold_entry:
            current_buying = gold_entry.get("BuyRate")

            # Optional: Log only when price updates (remove condition to log every tick)
            if current_buying != last_buying_price:
                last_buying_price = current_buying

                gold_data = {
                    "timestamp": datetime.now().isoformat(),
                    "source": "Kuveyt Türk",
                    "currency_pair": "XAU/TRY",
                    "buying": current_buying,
                    "selling": gold_entry.get("SellRate"),
                    "unit": "gram",
                    "change_rate": gold_entry.get("ChangeRate"),
                    "change_rate_direction": (
                        "down" if gold_entry.get("ChangeRateNegative") else "up"
                    ),
                }

                with open(
                    FILE_PATH, "a", newline="", encoding="utf-8"
                ) as csv_file:
                    writer = csv.DictWriter(csv_file, fieldnames=FIELDNAMES)
                    writer.writerow(gold_data)

                print(f"[{gold_data['timestamp']}] Saved: {gold_data['buying']}")

    except requests.exceptions.RequestException as req_err:
        print(f"Network error: {req_err}")
    except Exception as e:
        print(f"Unexpected error: {e}")

    time.sleep(300)




















# import requests
# from bs4 import BeautifulSoup
# import json
# from datetime import datetime
# import time
# import csv
# import os

# url = "https://www.kuveytturk.com.tr/ck0d84?B83A1EF44DD940F2FEC85646BDB25EA0"

# # Fetch data from the API
# fieldnames = [
#     "timestamp",
#     "source",
#     "currency_pair",
#     "buying",
#     "selling",
#     "unit",
#     "change_rate",
#     "change_rate_direction",
# ]


# try:

#     while True:

#         data_from_kt = requests.get(url=url)
#         new_entry = data_from_kt.json()

#         gold_data = {}
#         for d in new_entry:
#             if "ALT" in d["Title"]:
#                 gold_data = {
#                     "timestamp": datetime.now().isoformat(),  # ISO format
#                     "source": "Kuvveyt Türk",  # Veri kaynağı
#                     "currency_pair": "XAU/TRY",  # Altın/TL
#                     "buying": d["BuyRate"],  # Alış fiyatı
#                     "selling": d["SellRate"],  # Satış fiyatı
#                     "unit": "gram",  # Birim (gram, ons, kg)
#                     "change_rate": d["ChangeRate"],  # Yüzde değişim
#                     "change_rate_direction": (
#                         "up" if not d["ChangeRateNegative"] else "down"
#                     ),  # up/down/stable
#                 }

#         print(gold_data)

#         with open("./data/xau.csv", "a+", newline="", encoding="utf-8") as csv_file:

#             writer = csv.DictWriter(f=csv_file, fieldnames=fieldnames)

#             csv_file.seek(0, os.SEEK_END)
#             if csv_file.tell() == 0:
#                 writer.writeheader()

#             writer.writerow(gold_data)

#         time.sleep(5)

# except Exception as e:
#     print(e)
