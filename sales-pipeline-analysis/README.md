# Sales Pipeline Analysis

A small business operations project that summarizes a sample sales pipeline and highlights where deals may be getting stuck.

## Questions
- What is total pipeline value and weighted pipeline value?
- How much value sits in each stage?
- Which deals are overdue for a next action?
- What is the win rate among closed deals?

## Run
Install pandas: `pip install pandas`
Run: `python pipeline_analysis.py`

The script reads `pipeline.csv` and prints a stage summary, weighted value, overdue follow-ups, and closed-deal win rate.

## Business logic
Weighted pipeline = deal value × stage probability. Probabilities are illustrative assumptions in the CSV, not calibrated historical conversion rates.

## Limitations
Synthetic sample data, no CRM integration, and no forecasting guarantee. Use real stage definitions and validated conversion rates before making sales decisions.
