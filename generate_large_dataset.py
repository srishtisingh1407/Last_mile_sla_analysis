import pandas as pd
from datetime import timedelta
import random


df = pd.read_csv("data/delivery_orders.csv")

expanded_data = []

order_counter = 1000

for i in range(50): 
    temp = df.copy()

    
    shift_minutes = random.randint(0, 5)

    for col in ["order_time", "packed_time", "dispatch_time", "delivery_time", "expected_time"]:
        temp[col] = pd.to_datetime(temp[col]) + timedelta(minutes=shift_minutes)

   
    temp["order_id"] = temp["order_id"].apply(
        lambda x: f"D{order_counter + random.randint(1,999)}"
    )

    expanded_data.append(temp)
    order_counter += 1000


final_df = pd.concat(expanded_data)


final_df.to_csv("data/delivery_orders_large.csv", index=False)

print("Large dataset created")
print(f"Total rows: {len(final_df)}")
