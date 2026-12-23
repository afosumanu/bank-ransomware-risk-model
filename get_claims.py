"""Pull U.S. financial-sector leak-site claims from the Project 1 database."""
import sqlite3

import pandas as pd

DB = "../ransomware-economics/data/ransomware.db"

con = sqlite3.connect(DB)
fin = pd.read_sql("""
    SELECT victim, "group", month, sector
    FROM victims
    WHERE country = 'US'
      AND (sector LIKE '%inanc%' OR sector LIKE '%ank%')
    ORDER BY month
""", con)
fin["is_bank"] = ""          # you fill this in by hand (step 5)
fin.to_csv("data/us_financial_claims.csv", index=False)
print(len(fin), "claims saved to data/us_financial_claims.csv")
print("Months covered:", fin["month"].min(), "to", fin["month"].max())