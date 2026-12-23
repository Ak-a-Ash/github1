# E-commerce Product Analytics Case Study

A portfolio project showing how product and business teams can use event-level data to understand conversion, retention, and revenue.

## Business questions
- How many users move from visit to purchase?
- Which funnel stage loses the most users?
- What is average order value and revenue by acquisition channel?
- What share of customers return to purchase in a later month?

## Tools
SQL (SQLite-compatible), CSV, Excel/Power BI-ready outputs.

## Run
Load `events.csv` into a table named `events`, then run `analysis.sql`.

## Metrics
- Funnel conversion: distinct users at stage / distinct visitors
- Purchase conversion: users with purchase / users with visit
- AOV: purchase revenue / number of purchase events
- Monthly returning customer: customer purchasing in a month after their first purchase month

## Data & limitations
The dataset is small, fictional, and generated for practice. It is not representative of a real company's performance. Queries use simplified event definitions and should be adapted to production tracking standards.

## Suggested next step
Build a Power BI report with funnel, channel, and monthly cohort views; add tracking-quality checks before drawing business conclusions.
