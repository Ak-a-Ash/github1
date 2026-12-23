# Finance Operations KPI Dashboard

Simple Streamlit dashboard using synthetic accounts-payable data. Demonstrates translating finance operations data into KPIs and an exception-focused view—useful for a ClearTax Forward Deployed Engineer portfolio.

## KPIs
- Total invoice value
- Average invoice value
- Paid vs pending invoice count
- Payment status and vendor-level summaries

## Run
```bash
pip install -r requirements.txt
streamlit run dashboard.py
```

All included data is fictional. Dashboard metrics are illustrative, not accounting advice. In real projects, define KPI rules with finance stakeholders and validate totals against source systems.