SELECT COUNT(*) AS new_users
FROM customers
WHERE strftime('%Y-%m', signup_date) = ?;