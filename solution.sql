WITH credits AS (
  SELECT order_id, SUM(cents) AS refunded
  FROM refunds GROUP BY order_id
)
SELECT COALESCE(SUM(o.cents),0) AS gross,
       COALESCE(SUM(o.cents-COALESCE(c.refunded,0)),0) AS net
FROM orders AS o LEFT JOIN credits AS c ON o.id=c.order_id;
