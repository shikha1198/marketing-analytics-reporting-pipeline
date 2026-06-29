SELECT COUNT(DISTINCT s1.customer_id) AS returning_users
FROM sessions s1
WHERE strftime('%Y-%m', s1.session_date) = ?
AND EXISTS (
    SELECT 1
    FROM sessions s2
    WHERE s2.customer_id = s1.customer_id
    AND s2.session_date < date(? || '-01')
);