SELECT
  center_id,
  COUNT(*) AS total_orders,
  COUNT(CASE WHEN delivery_time > expected_time THEN 1 END) AS late_orders,
  ROUND(
    COUNT(CASE WHEN delivery_time > expected_time THEN 1 END) * 100.0 / COUNT(*),
    2
  ) AS sla_breach_pct
FROM delivery_orders
GROUP BY center_id;
