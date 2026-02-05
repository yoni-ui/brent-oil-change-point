"""
Prepare data for dashboard without running full PyMC model.
Generates placeholder change point results and processes price data.
Run this if you haven't run the full Jupyter notebook yet.
"""

import sys
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
DATA = BASE / "data"
PRICE_CSV = DATA / "BrentOilPrices.csv"  # Main data source

def main():
    import pandas as pd

    DATA.mkdir(parents=True, exist_ok=True)

    # Load prices
    if not PRICE_CSV.exists():
        print(f"Error: BrentOilPrices.csv not found. Expected at data/BrentOilPrices.csv")
        sys.exit(1)
    df = pd.read_csv(PRICE_CSV)
    df.columns = ["Date", "Price"]
    df["Date"] = pd.to_datetime(df["Date"], errors="coerce")
    df = df.dropna()
    df["Price"] = pd.to_numeric(df["Price"], errors="coerce")
    df = df.dropna()
    df = df.sort_values("Date").reset_index(drop=True)

    # Export for API
    df_exp = df.copy()
    df_exp["Date"] = df_exp["Date"].dt.strftime("%Y-%m-%d")
    df_exp[["Date", "Price"]].to_json(DATA / "prices_for_api.json", orient="records", date_format="iso")
    df.to_csv(DATA / "processed_prices.csv", index=False)

    # Placeholder change point (e.g., 2008 financial crisis - approximate index)
    # Find index near 2008-09
    crisis_date = pd.Timestamp("2008-09-15")
    idx = (df["Date"] - crisis_date).abs().argmin()
    row = df.iloc[idx]
    before = df.iloc[:idx]["Price"].mean()
    after = df.iloc[idx:]["Price"].mean()
    pct = 100 * (after - before) / before if before else 0

    results = pd.DataFrame([{
        "change_point_date": str(row["Date"].date()),
        "change_point_index": int(idx),
        "mu_before_usd": round(before, 2),
        "mu_after_usd": round(after, 2),
        "pct_change": round(pct, 2),
    }])
    results.to_csv(DATA / "change_point_results.csv", index=False)

    print("Dashboard data prepared:")
    print(f"  - {DATA / 'prices_for_api.json'}")
    print(f"  - {DATA / 'change_point_results.csv'}")
    print(f"  - Change point placeholder: {results.iloc[0]['change_point_date']}")

if __name__ == "__main__":
    main()
