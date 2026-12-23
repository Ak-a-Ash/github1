# AI Invoice Processing Agent

Portfolio demo for invoice extraction, expense categorization, validation and exception flags. Built with Python, Streamlit and Pandas; Gemini API integration is optional.

## Run locally
pip install -r requirements.txt
streamlit run app.py

## Features
- Extract vendor, invoice number/date, currency, subtotal, tax and total from text
- Categorize common expense types
- Flag missing values, negative amounts and total mismatches
- Export extracted data to JSON and CSV
- Optional Gemini extraction for unstructured invoice text

Set GEMINI_API_KEY as an environment variable to use Gemini. Never commit secrets or real customer invoices. AI output must be verified against source documents. This is a portfolio demo, not a production finance system.