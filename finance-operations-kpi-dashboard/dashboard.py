from pathlib import Path
import pandas as pd
import streamlit as st

st.set_page_config(page_title='Finance Ops KPI Dashboard', layout='wide')
st.title('Finance Operations KPI Dashboard')
st.caption('Synthetic accounts-payable dataset • Portfolio demo')
df = pd.read_csv(Path(__file__).parent / 'ap_sample.csv')
statuses = ['All'] + sorted(df['status'].unique().tolist())
status = st.selectbox('Filter by payment status', statuses)
view = df if status == 'All' else df[df['status'] == status]

total_value = view['amount'].sum()
paid_count = int((view['status'] == 'Paid').sum())
pending_count = int((view['status'] == 'Pending').sum())
avg_invoice = view['amount'].mean() if len(view) else 0

a,b,c,d = st.columns(4)
a.metric('Invoice value', f'₹{total_value:,.0f}')
b.metric('Invoices', len(view))
c.metric('Paid / Pending', f'{paid_count} / {pending_count}')
d.metric('Average invoice', f'₹{avg_invoice:,.0f}')

st.subheader('Invoice records')
st.dataframe(view, use_container_width=True)
st.subheader('Value by vendor')
vendor_summary = view.groupby('vendor', as_index=False)['amount'].sum().sort_values('amount', ascending=False)
st.bar_chart(vendor_summary.set_index('vendor'))
st.subheader('Pending items to review')
pending = view[view['status'] == 'Pending']
st.dataframe(pending, use_container_width=True)
st.download_button('Download filtered data', view.to_csv(index=False), 'filtered_ap_data.csv', 'text/csv')
st.caption('Illustrative metrics only. Confirm KPI definitions and source totals with finance stakeholders before operational use.')