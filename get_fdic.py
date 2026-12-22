"""Download every active FDIC-insured bank with its total assets."""
from io import StringIO

import pandas as pd
import requests

URL = "https://api.fdic.gov/banks/institutions"
params = {
    "filters": "ACTIVE:1",
    "fields": "NAME,STALP,ASSET",   # ASSET is in thousands of dollars
    "limit": 10000,
    "format": "csv",
}
r = requests.get(URL, params=params, timeout=60)
r.raise_for_status()
banks = pd.read_csv(StringIO(r.text))
banks.to_csv("data/fdic_banks.csv", index=False)

assets_bn = banks["ASSET"] / 1e6            # thousands -> billions
mid = banks[(assets_bn >= 10) & (assets_bn <= 50)]
print(f"Active FDIC-insured banks: {len(banks):,}")
print(f"Banks with $10B-$50B in assets: {len(mid):,}")