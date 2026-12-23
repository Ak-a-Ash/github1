# Finance Data Reconciliation Tool

Portfolio project aligned to finance operations and customer delivery: compare invoice and payment exports, identify unmatched records and amount/date differences, and produce an exception report.

## What it does
- Match records by invoice ID
- Flag invoice IDs missing from either source
- Detect amount mismatches and payment-date gaps
- Export a CSV exception report
- Includes synthetic sample data only

## Run
```bash
pip install -r requirements.txt
python reconcile.py
```

Edit the sample CSV files to explore more cases. Never use real customer financial data in a public repository.

## Limitations
Simple exact invoice-ID matching; production reconciliation needs configurable tolerances, currency handling, duplicate detection, audit logs and secure data access.