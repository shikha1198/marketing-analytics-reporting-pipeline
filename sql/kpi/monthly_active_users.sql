SELECT COUNT(DISTINCT customer_id) AS monthly_active_users
FROM sessions
WHERE strftime('%Y-%m', session_date) = ?;