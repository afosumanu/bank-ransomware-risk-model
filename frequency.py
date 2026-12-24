"""Turn bank leak-site claims into an attack-rate range for inputs.py."""
import pandas as pd

FULL_YEARS = [2023, 2024, 2025]     # only complete calendar years
REFUSE_SHARE = 0.72                 # 1 - 28% payment rate (Chainalysis, 2025)

claims = pd.read_csv("data/us_financial_claims.csv")
claims["year"] = claims["month"].astype(str).str[:4].astype(int)
is_bank = claims["is_bank"].astype(str).str.strip().str.lower() == "yes"

per_year = (claims[is_bank].groupby("year").size()
            .reindex(FULL_YEARS, fill_value=0))
per_year.rename("banks_posted").to_csv("data/bank_claims_per_year.csv")  # counts only: safe to publish

fdic_banks = len(pd.read_csv("data/fdic_banks.csv"))   # from Step 3a

avg_posted = per_year.mean()
posting_rate = avg_posted / fdic_banks
corrected_rate = posting_rate / REFUSE_SHARE

print("Banks posted per year:")
print(per_year.to_string())
print(f"\nAverage per year:          {avg_posted:.1f}")
print(f"Active FDIC banks:         {fdic_banks:,}")
print(f"Posting rate (move 1):     {posting_rate:.5f} a year")
print(f"Corrected rate (move 2):   {corrected_rate:.5f} a year  "
      f"(about 1 in {1 / corrected_rate:,.0f} banks)" if corrected_rate else "")