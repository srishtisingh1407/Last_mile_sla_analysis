import duckdb

# Connect to in-memory DuckDB
con = duckdb.connect()

# Run a test query
query = """
SELECT
  center_id,
  COUNT(*) AS total_orders,
  COUNT(CASE WHEN delivery_time > expected_time THEN 1 END) AS late_orders,
  ROUND(
    COUNT(CASE WHEN delivery_time > expected_time THEN 1 END) * 100.0 / COUNT(*),
    2
  ) AS sla_breach_pct
FROM read_csv_auto('data/delivery_orders_large.csv')
GROUP BY center_id;
"""

result = con.execute(query).fetchdf()
print(result)
