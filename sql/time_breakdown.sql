SELECT
  center_id,
  AVG(TIMESTAMPDIFF(MINUTE, order_time, packed_time)) AS avg_prep_time,
  AVG(TIMESTAMPDIFF(MINUTE, packed_time, dispatch_time)) AS avg_dispatch_delay,
  AVG(TIMESTAMPDIFF(MINUTE, dispatch_time, delivery_time)) AS avg_rider_time
FROM delivery_orders
GROUP BY center_id;
