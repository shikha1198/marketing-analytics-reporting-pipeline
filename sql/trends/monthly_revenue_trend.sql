SELECT
    strftime('%Y-%m', order_date) AS month,
    SUM(amount) AS monthly_gmv
FROM orders
GROUP BY strftime('%Y-%m', order_date)
ORDER BY month;