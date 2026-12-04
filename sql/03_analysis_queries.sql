USE support_analytics;

-- 1. Total tickets received each day
SELECT DATE(created_at) AS ticket_date,
       COUNT(*) AS total_tickets
FROM support_tickets
GROUP BY DATE(created_at)
ORDER BY ticket_date;

-- 2. Tickets grouped by current status
SELECT status, COUNT(*) AS ticket_count
FROM support_tickets
GROUP BY status
ORDER BY ticket_count DESC;

-- 3. Average resolution time by issue category
SELECT category,
       ROUND(AVG(resolution_hours), 2) AS avg_resolution_hours
FROM support_tickets
WHERE status = 'Resolved'
GROUP BY category
ORDER BY avg_resolution_hours DESC;

-- 4. Ticket volume by priority
SELECT priority, COUNT(*) AS ticket_count
FROM support_tickets
GROUP BY priority
ORDER BY FIELD(priority, 'Urgent', 'High', 'Medium', 'Low');

-- 5. Unresolved tickets by priority
SELECT priority, COUNT(*) AS unresolved_tickets
FROM support_tickets
WHERE status IN ('Open', 'In Progress')
GROUP BY priority
ORDER BY unresolved_tickets DESC;

-- 6. Resolved tickets completed within 24 hours
SELECT
    COUNT(*) AS resolved_tickets,
    SUM(CASE WHEN resolution_hours <= 24 THEN 1 ELSE 0 END) AS resolved_within_24_hours,
    ROUND(
        100.0 * SUM(CASE WHEN resolution_hours <= 24 THEN 1 ELSE 0 END) / COUNT(*),
        2
    ) AS percent_within_24_hours
FROM support_tickets
WHERE status = 'Resolved';

-- 7. Ticket count by support channel
SELECT channel, COUNT(*) AS ticket_count
FROM support_tickets
GROUP BY channel
ORDER BY ticket_count DESC;

-- 8. Average resolution time by customer segment
SELECT c.customer_segment,
       ROUND(AVG(t.resolution_hours), 2) AS avg_resolution_hours
FROM support_tickets AS t
JOIN customers AS c ON c.customer_id = t.customer_id
WHERE t.status = 'Resolved'
GROUP BY c.customer_segment
ORDER BY avg_resolution_hours DESC;
