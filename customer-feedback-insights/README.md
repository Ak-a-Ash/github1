# Customer Feedback Insights

A beginner-friendly customer/product analytics prototype that turns feedback text into a transparent theme summary for prioritization.

## What it does
- Loads a CSV of customer feedback, product area, and rating
- Applies simple keyword-based tags for themes (speed, usability, pricing, support, bugs)
- Summarizes feedback volume and average rating by theme
- Exports a tagged CSV for further analysis in Excel or Power BI

## Run
`pip install pandas`
`python feedback_insights.py`

## Important
This is a transparent rule-based tagging demo, not a trained sentiment model. Keywords may miss context, sarcasm, or mixed feedback. Review tagged records manually before using them for product decisions.
