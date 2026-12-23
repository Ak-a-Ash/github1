-- E-commerce Product Analytics (SQLite-compatible)
-- Table: events(event_id, user_id, event_date, event_name, channel, order_value)

-- 1. Funnel users and conversion from visit
WITH stages AS (
  SELECT
    COUNT(DISTINCT CASE WHEN event_name = 'visit' THEN user_id END) AS visitors,
    COUNT(DISTINCT CASE WHEN event_name = 'signup' THEN user_id END) AS signups,
    COUNT(DISTINCT CASE WHEN event_name = 'add_to_cart' THEN user_id END) AS cart_users,
    COUNT(DISTINCT CASE WHEN event_name = 'purchase' THEN user_id END) AS buyers
  FROM events
)
SELECT *,
  ROUND(100.0 * signups / NULLIF(visitors, 0), 1) AS visit_to_signup_pct,
  ROUND(100.0 * cart_users / NULLIF(visitors, 0), 1) AS visit_to_cart_pct,
  ROUND(100.0 * buyers / NULLIF(visitors, 0), 1) AS visit_to_purchase_pct
FROM stages;

-- 2. Revenue, orders, and average order value by channel
SELECT channel,
       COUNT(*) AS purchase_events,
       SUM(order_value) AS revenue,
       ROUND(AVG(order_value), 2) AS average_order_value
FROM events
WHERE event_name = 'purchase'
GROUP BY channel
ORDER BY revenue DESC;

-- 3. Monthly buyers and revenue
SELECT substr(event_date, 1, 7) AS month,
       COUNT(DISTINCT user_id) AS buyers,
       SUM(order_value) AS revenue
FROM events
WHERE event_name = 'purchase'
GROUP BY substr(event_date, 1, 7)
ORDER BY month;

-- 4. First purchase month and later repeat buyers (simple cohort indicator)
WITH first_purchase AS (
  SELECT user_id, MIN(substr(event_date, 1, 7)) AS first_month
  FROM events
  WHERE event_name = 'purchase'
  GROUP BY user_id
),
monthly_purchase AS (
  SELECT DISTINCT user_id, substr(event_date, 1, 7) AS purchase_month
  FROM events
  WHERE event_name = 'purchase'
)
SELECT fp.first_month,
       COUNT(DISTINCT fp.user_id) AS first_month_buyers,
       COUNT(DISTINCT CASE WHEN mp.purchase_month > fp.first_month THEN mp.user_id END) AS repeat_buyers_later
FROM first_purchase fp
LEFT JOIN monthly_purchase mp ON fp.user_id = mp.user_id
GROUP BY fp.first_month
ORDER BY fp.first_month;
