SELECT
ROUND(

COUNT(*) *100.0

/

(
SELECT COUNT(DISTINCT customer_id)
FROM orders
)

,2)

AS repeat_purchase_rate

FROM(

SELECT customer_id

FROM orders

GROUP BY customer_id

HAVING COUNT(*)>1

);