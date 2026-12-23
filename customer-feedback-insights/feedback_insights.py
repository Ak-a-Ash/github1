"""Transparent rule-based tagging of customer feedback."""
from pathlib import Path
import pandas as pd

DATA = Path(__file__).with_name("feedback.csv")
OUT = Path(__file__).with_name("tagged_feedback.csv")
df = pd.read_csv(DATA)

required = {"feedback_id", "product_area", "rating", "feedback_text"}
missing = required - set(df.columns)
if missing:
    raise ValueError(f"Missing required columns: {sorted(missing)}")

df["rating"] = pd.to_numeric(df["rating"], errors="coerce")
theme_keywords = {
    "Performance": ["slow", "load", "speed"],
    "Usability": ["easy to use", "navigation", "confusing", "settings", "layout", "onboarding"],
    "Payment": ["payment", "checkout", "failed"],
    "Support": ["support", "respond", "resolved"],
    "Pricing & Value": ["price", "high", "value", "features"],
    "Reliability": ["crash", "crashes", "bug", "failing"],
}

def tag_feedback(text):
    text = str(text).lower()
    matches = [theme for theme, words in theme_keywords.items()
               if any(word in text for word in words)]
    return "; ".join(matches) if matches else "Other / Review"

df["themes"] = df["feedback_text"].apply(tag_feedback)
df.to_csv(OUT, index=False)

exploded = df.assign(theme=df["themes"].str.split("; ")).explode("theme")
summary = exploded.groupby("theme").agg(
    feedback_count=("feedback_id", "count"),
    average_rating=("rating", "mean")
).sort_values("feedback_count", ascending=False)

print("FEEDBACK THEMES")
print(summary.round(2).to_string())
print(f"\nTagged file written to: {OUT.name}")
print("Review multi-theme rows and keyword tags before using insights.")
