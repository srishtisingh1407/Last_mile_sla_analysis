SELECT
  order_hour,
  COUNT(*) AS total_orders,
  COUNT(CASE WHEN delivery_time > expected_time THEN 1 END) AS late_orders
FROM delivery_orders
GROUP BY order_hour
ORDER BY order_hour;
