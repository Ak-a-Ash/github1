"""Sales pipeline summary using illustrative sample data."""
from pathlib import Path
import pandas as pd

DATA = Path(__file__).with_name("pipeline.csv")
df = pd.read_csv(DATA)
df["next_action_date"] = pd.to_datetime(df["next_action_date"], errors="coerce")
df["deal_value"] = pd.to_numeric(df["deal_value"], errors="coerce")
df["stage_probability"] = pd.to_numeric(df["stage_probability"], errors="coerce")

required = {"deal_id", "stage", "deal_value", "stage_probability", "next_action_date", "status"}
missing = required - set(df.columns)
if missing:
    raise ValueError(f"Missing required columns: {sorted(missing)}")

df["weighted_value"] = df["deal_value"] * df["stage_probability"]
open_deals = df[df["status"].eq("Open")]

print("\nPIPELINE BY STAGE")
print(open_deals.groupby("stage", dropna=False).agg(
    deals=("deal_id", "count"),
    pipeline_value=("deal_value", "sum"),
    weighted_value=("weighted_value", "sum")
).sort_values("pipeline_value", ascending=False).to_string())

print(f"\nOpen pipeline value: {open_deals['deal_value'].sum():,.0f}")
print(f"Weighted open pipeline: {open_deals['weighted_value'].sum():,.0f}")

today = pd.Timestamp.today().normalize()
overdue = open_deals[open_deals["next_action_date"] < today]
print(f"\nOVERDUE FOLLOW-UPS ({len(overdue)})")
if overdue.empty:
    print("No overdue follow-ups based on today's date.")
else:
    print(overdue[["deal_id", "company", "owner", "stage", "next_action_date", "deal_value"]].to_string(index=False))

closed = df[df["status"].isin(["Won", "Lost"])]
win_rate = (closed["status"].eq("Won").mean() * 100) if not closed.empty else float("nan")
print(f"\nClosed-deal win rate: {win_rate:.1f}% ({closed['status'].eq('Won').sum()} wins / {len(closed)} closed deals)")
