import json
import os
import re
import pandas as pd
import streamlit as st

st.set_page_config(page_title='AI Invoice Processing Agent', page_icon='🧾', layout='wide')
st.title('🧾 AI Invoice Processing Agent')
st.caption('Portfolio demo: extract, categorize and validate invoice data')

SAMPLE = '''Vendor: Northstar Office Supplies
Invoice Number: INV-2026-1042
Invoice Date: 2026-12-10
Currency: INR
Category: Office Supplies
Subtotal: 12500.00
Tax: 2250.00
Total: 14750.00
'''

def field(text, label):
    match = re.search(rf'(?im)^\\s*{re.escape(label)}\\s*[:=]\\s*(.+?)\\s*$', text)
    return match.group(1).strip() if match else None

def amount(text, label):
    match = re.search(rf'(?im)^\\s*{re.escape(label)}\\s*[:=]\\s*(-?[\\d,]+(?:\\.\\d{{1,2}})?)', text)
    return float(match.group(1).replace(',', '')) if match else None

def categorize(text):
    text = text.lower()
    if any(x in text for x in ['software', 'subscription', 'cloud', 'saas']): return 'Software & IT'
    if any(x in text for x in ['travel', 'hotel', 'flight', 'cab']): return 'Travel'
    if any(x in text for x in ['office', 'stationery', 'paper']): return 'Office Supplies'
    if any(x in text for x in ['food', 'restaurant', 'catering']): return 'Meals'
    return 'Other / Review'

def local_extract(text):
    return {'vendor': field(text, 'Vendor'), 'invoice_number': field(text, 'Invoice Number'),
            'invoice_date': field(text, 'Invoice Date'), 'currency': field(text, 'Currency') or 'INR',
            'category': field(text, 'Category') or categorize(text), 'subtotal': amount(text, 'Subtotal'),
            'tax': amount(text, 'Tax'), 'total': amount(text, 'Total'), 'method': 'Rule-based parser'}

def gemini_extract(text):
    api_key = os.getenv('GEMINI_API_KEY')
    if not api_key: raise RuntimeError('Set GEMINI_API_KEY in your environment first.')
    from google import genai
    client = genai.Client(api_key=api_key)
    prompt = 'Extract invoice fields as JSON: vendor, invoice_number, invoice_date, currency, category, subtotal, tax, total. Use null for missing fields; do not invent.\\n' + text
    response = client.models.generate_content(model='gemini-2.5-flash', contents=prompt)
    raw = response.text.strip().replace('```json', '').replace('```', '').strip()
    data = json.loads(raw)
    data['method'] = 'Gemini API'
    return data

def validate(data):
    issues = []
    for key in ['vendor', 'invoice_number', 'invoice_date', 'total']:
        if not data.get(key): issues.append('Missing required field: ' + key)
    for key in ['subtotal', 'tax', 'total']:
        try:
            if data.get(key) is not None and float(data[key]) < 0: issues.append(key + ' is negative; review it.')
        except (TypeError, ValueError): issues.append(key + ' is not numeric.')
    if all(data.get(k) is not None for k in ['subtotal', 'tax', 'total']):
        if abs(float(data['subtotal']) + float(data['tax']) - float(data['total'])) > 0.02:
            issues.append('Subtotal + tax does not match total.')
    return issues

method = st.radio('Extraction method', ['Rule-based (no key needed)', 'Gemini API (optional)'], horizontal=True)
upload = st.file_uploader('Upload invoice text (.txt)', type=['txt'])
source = upload.getvalue().decode('utf-8', errors='replace') if upload else SAMPLE
source = st.text_area('Invoice source text', source, height=190)
if st.button('Extract and validate', type='primary'):
    try:
        data = gemini_extract(source) if method.startswith('Gemini') else local_extract(source)
        st.session_state['data'] = data
        st.session_state['issues'] = validate(data)
    except Exception as error: st.error('Extraction failed: ' + str(error))

if 'data' in st.session_state:
    data = st.session_state['data']
    issues = st.session_state['issues']
    st.subheader('Extracted fields')
    st.dataframe(pd.DataFrame([data]), use_container_width=True)
    st.subheader('Validation checks')
    if issues:
        for issue in issues: st.warning(issue)
    else: st.success('Basic checks passed. Verify every field against the source.')
    left, right = st.columns(2)
    with left: st.download_button('Download JSON', json.dumps(data, indent=2), 'invoice_extracted.json', 'application/json')
    with right: st.download_button('Download CSV', pd.DataFrame([data]).to_csv(index=False), 'invoice_extracted.csv', 'text/csv')
st.caption('Demo only—not a production accounting, tax or payment system. AI output may be wrong; verify it.')