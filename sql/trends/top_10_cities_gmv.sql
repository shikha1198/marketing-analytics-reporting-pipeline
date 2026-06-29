SELECT
    c.city,
    ROUND(SUM(o.amount),2) AS gmv
FROM customers c

JOIN orders o
ON c.customer_id = o.customer_id

GROUP BY c.city

ORDER BY gmv DESC

LIMIT 10;