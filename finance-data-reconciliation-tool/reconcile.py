from pathlib import Path
import pandas as pd

BASE = Path(__file__).parent
invoices = pd.read_csv(BASE / 'invoices.csv')
payments = pd.read_csv(BASE / 'payments.csv')

merged = invoices.merge(payments, on='invoice_id', how='outer', suffixes=('_invoice', '_payment'), indicator=True)

def classify(row):
    if row['_merge'] == 'left_only':
        return 'Invoice without payment record'
    if row['_merge'] == 'right_only':
        return 'Payment without invoice record'
    if pd.isna(row['invoice_amount']) or pd.isna(row['payment_amount']):
        return 'Missing amount; review'
    if pd.isna(row['currency_invoice']) or pd.isna(row['currency_payment']):
        return 'Missing currency; review'
    if row['currency_invoice'] != row['currency_payment']:
        return 'Currency mismatch'
    if abs(row['invoice_amount'] - row['payment_amount']) > 0.01:
        return 'Amount mismatch'
    return 'Matched'

merged['reconciliation_status'] = merged.apply(classify, axis=1)
merged['amount_difference'] = merged['invoice_amount'] - merged['payment_amount']
report = merged[merged['reconciliation_status'] != 'Matched'].copy()
report.to_csv(BASE / 'reconciliation_exceptions.csv', index=False)

print('Reconciliation summary')
print(merged['reconciliation_status'].value_counts(dropna=False).to_string())
print(f'\\nException report saved: {BASE / "reconciliation_exceptions.csv"}')
print('Review exceptions against source records before taking action.')
