-- Each paid customer contributes at most once per calendar month.
WITH RECURSIVE monthly AS (
    SELECT DISTINCT customer, substr(purchased, 1, 7) AS month
    FROM orders
    WHERE status='paid' AND substr(purchased, 1, 7) <= :cutoff
), first_order AS (
    SELECT customer, min(month) AS cohort FROM monthly GROUP BY customer
), cohorts AS (
    SELECT cohort, count(*) AS size FROM first_order GROUP BY cohort
), periods(n) AS (
    SELECT 0 UNION ALL SELECT n+1 FROM periods WHERE n < 5
), grid AS (
    SELECT cohort, size, n,
           strftime('%Y-%m',cohort || '-01','+' || n || ' months') AS target
    FROM cohorts CROSS JOIN periods
), counts AS (
    SELECT f.cohort, m.month, count(*) AS active
    FROM monthly m JOIN first_order f USING(customer)
    GROUP BY f.cohort, m.month
)
-- NULL indicates a future month. Zero means nobody returned.
SELECT g.cohort, g.size, g.n,
       CASE WHEN g.target<=:cutoff THEN coalesce(c.active,0) END AS active
FROM grid g LEFT JOIN counts c ON g.cohort=c.cohort AND g.target=c.month
ORDER BY g.cohort, g.n;
