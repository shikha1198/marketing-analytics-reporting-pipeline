SELECT
ROUND(

SUM(amount)

/

COUNT(DISTINCT customer_id)

,2)

AS revenue_per_customer

FROM orders;