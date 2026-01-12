import duckdb
import matplotlib.pyplot as plt
import os

os.makedirs("plots", exist_ok=True)

con = duckdb.connect()

df = con.execute("""
SELECT *,
  (delivery_time - order_time) AS total_time,
  (packed_time - order_time) AS prep_time,
  (dispatch_time - packed_time) AS dispatch_delay,
  (delivery_time - dispatch_time) AS rider_time
FROM read_csv_auto('data/delivery_orders_large.csv')
""").fetchdf()

df['total_time'] = df['total_time'].dt.total_seconds() / 60
df['prep_time'] = df['prep_time'].dt.total_seconds() / 60
df['dispatch_delay'] = df['dispatch_delay'].dt.total_seconds() / 60
df['rider_time'] = df['rider_time'].dt.total_seconds() / 60

sla = con.execute("""
SELECT
  center_id,
  COUNT(*) AS total_orders,
  COUNT(CASE WHEN delivery_time > expected_time THEN 1 END) * 100.0 / COUNT(*) AS sla_breach_pct
FROM read_csv_auto('data/delivery_orders_large.csv')
GROUP BY center_id
""").fetchdf()

plt.figure()
plt.bar(sla['center_id'], sla['sla_breach_pct'])
plt.xlabel("Center")
plt.ylabel("SLA Breach %")
plt.title("SLA Breach % by Center")
plt.savefig("plots/sla_breach_by_center.png")
plt.close()

time_breakdown = df.groupby('center_id')[['prep_time', 'dispatch_delay', 'rider_time']].mean()

time_breakdown.plot(kind='bar')
plt.xlabel("Center")
plt.ylabel("Minutes")
plt.title("Average Time Breakdown by Center")
plt.tight_layout()
plt.savefig("plots/time_breakdown_by_center.png")
plt.close()

peak = con.execute("""
SELECT
  order_hour,
  COUNT(CASE WHEN delivery_time > expected_time THEN 1 END) AS late_orders
FROM read_csv_auto('data/delivery_orders_large.csv')
GROUP BY order_hour
ORDER BY order_hour
""").fetchdf()

plt.figure()
plt.plot(peak['order_hour'], peak['late_orders'])
plt.xlabel("Hour of Day")
plt.ylabel("Late Orders")
plt.title("Late Orders by Hour")
plt.savefig("plots/late_orders_by_hour.png")
plt.close()

plt.figure()
plt.scatter(df['prep_time'], df['total_time'])
plt.xlabel("Prep Time (minutes)")
plt.ylabel("Total Delivery Time (minutes)")
plt.title("Prep Time vs Total Delivery Time")
plt.savefig("plots/prep_vs_total_time.png")
plt.close()

print("Plots generated successfully")
