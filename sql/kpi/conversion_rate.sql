SELECT
ROUND(
(
COUNT(DISTINCT o.customer_id) * 100.0
/
COUNT(DISTINCT s.customer_id)
),2)
AS conversion_rate
FROM sessions s

LEFT JOIN orders o
ON s.customer_id = o.customer_id

AND strftime('%Y-%m', o.order_date)=?

WHERE strftime('%Y-%m', s.session_date)=?;