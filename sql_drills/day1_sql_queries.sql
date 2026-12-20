-- Day 1 sql queries

WITH CTE AS (SELECT *,
                    ROW_NUMBER() OVER(PARTITION BY order_id ORDER BY updated_at DESC) as ranked_orders
             FROM
                    orders_raw
             )

SELECT order_id,
       customer_id,
       status,
       amount,
       updated_at
FROM CTE
WHERE ranked_orders=1;


--2nd problem

SELECT COALESCE(s.order_id,t.order_id) AS order_id,
       s.amount AS src_amount,
       t.amount AS tgt_amount,
       CASE
       WHEN t.order_id IS NULL THEN 'MISSING_IN_TARGET'
       WHEN s.order_id IS NULL THEN 'EXTRA_IN_TARGET'
       WHEN s.amount != t.amount THEN 'AMOUNT_MISMATCH'
       END AS issue_type
FROM src_orders s
FULL OUTER JOIN tgt_orders t
ON s.order_id = t.order_id
WHERE t.order_id IS NULL
   OR s.order_id IS NULL
   OR s.amount != t.amount;