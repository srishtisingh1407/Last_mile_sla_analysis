# Last-Mile Delivery SLA & Operations Analysis

## Overview
This project analyzes last-mile delivery performance for a hyperlocal delivery system.  
The focus is on understanding **SLA breaches**, identifying **operational bottlenecks**, and analyzing how delivery performance varies across fulfillment centers and peak hours.

The analysis is done end-to-end using **Python, SQL (DuckDB), and Excel**, with visual outputs generated programmatically.

---

## Objectives
- Measure SLA breach percentage across fulfillment centers  
- Break down delivery delays into preparation, dispatch, and rider time  
- Identify peak-hour congestion patterns  
- Visualize operational inefficiencies to support decision-making  

---

## Dataset
- Simulated hyperlocal delivery operations data  
- Scaled programmatically using Python to resemble real-world order volumes  

**Key timestamps captured**
- Order placed  
- Order packed  
- Order dispatched  
- Order delivered  
- Expected delivery time  

Additional attributes:
- Fulfillment center ID  
- Order hour  
- Order day  

---

## Tools & Tech Stack
- Python  
- DuckDB (SQL on CSV)  
- Matplotlib  
- Excel  
- VS Code  

---

## Analysis & Visualizations

### SLA Breach Percentage by Center
This chart highlights fulfillment centers with consistently higher SLA violations, helping prioritize operational interventions.

![SLA Breach by Center](plots/sla_breach_by_center.png)

---

### Average Time Breakdown by Center
This visualization breaks down average delivery time into:
- Preparation time  
- Dispatch delay  
- Rider delivery time  

It helps isolate whether delays are store-driven or rider-driven.

![Time Breakdown by Center](plots/time_breakdown_by_center.png)

---

### Late Orders by Hour
This plot shows how late deliveries vary by hour of the day, clearly indicating peak-hour congestion.

![Late Orders by Hour](plots/late_orders_by_hour.png)

---

### Preparation Time vs Total Delivery Time
This scatter plot highlights the relationship between store preparation time and total delivery duration, showing a strong correlation between slow packing and SLA breaches.

![Prep vs Total Time](plots/prep_vs_total_time.png)

---

## Key Insights
- A small subset of fulfillment centers contributes disproportionately to SLA breaches  
- Store preparation time is the primary driver of delivery delays  
- Evening peak hours show a significant spike in late deliveries  
- Rider delivery time remains relatively stable across centers  

---

## Recommendations
- Add temporary pickers during peak demand windows  
- Pre-pack high-frequency items to reduce preparation time  
- Introduce dynamic dispatch thresholds during high-load periods  

---

## Project Structure
