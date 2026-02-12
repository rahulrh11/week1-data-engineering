import pandas as pd
import json
from datetime import datetime

def run_transactions_transform():
    print("Running transactions transform...")

today = datetime.utcnow().strftime("%Y-%m-%d")

df = pd.read_csv("../data/raw/transactions.csv")
df.columns = df.columns.str.lower().str.strip()
if "txn_time" in df.columns:
    df["txn_time"] = pd.to_datetime(df["txn_time"], errors="coerce", utc=True)
df.drop_duplicates(inplace=True)

with open(f"../data/raw/api_currency/{today}/rates.json") as f:
    rates = json.load(f)["conversion_rates"]

df["amount_in_usd"] = df.apply(lambda row: row["amount"] / rates.get(row["currency"], 1), axis=1)

df.to_csv("../data/processed/transactions_clean.csv", index=False)

print("Transactions cleaned and converted to USD!")
print("Transactions records after cleaning:", len(df))

if __name__ == "__main__":
    run_transactions_transform()
