import sys
import csv
import random
from time import perf_counter

FILE_PATH = 'D:\MSC\Semester 1\IT5042 - Programming for AI\Lab 9\sensors_data.csv'

# --- Initial Data Load ---
sensor_data = []
try:
    with open(FILE_PATH, mode='r') as file:
        reader = csv.DictReader(file)
        for row in reader:
            sensor_data.append({
                "sensor_id": row["sensor_id"],
                "location": row["location"],
                "soil_moisture": int(row["soil_moisture"]),
                "temperature": float(row["temperature"]),
                "ph": float(row["ph"]),
                "timestamp": float(row["timestamp"])
            })
    print(f"✅ Successfully loaded {len(sensor_data)} records from {FILE_PATH}\n")
except FileNotFoundError:
    print(f"❌ Error: '{FILE_PATH}' not found. Please ensure it is in the same directory.")
    sys.exit()

# ==========================================
# Part 1 - Functional ETL
# ==========================================
print("--- Part 1: Functional ETL ---")
# 1. map() to normalize soil moisture
normalized_moisture = list(map(lambda x: x["soil_moisture"] / 100, sensor_data))
print(f"Normalized Moisture (first 5): {normalized_moisture[:5]}")

# 2. filter() to keep records where temperature > 35°C
heat_stress = list(filter(lambda x: x["temperature"] > 35, sensor_data))
print(f"Heat Stress Records found: {len(heat_stress)} total records")

# 3. zip() to combine soil_moisture readings with pH values
moistures = [x["soil_moisture"] for x in sensor_data]
phs = [x["ph"] for x in sensor_data]
moisture_ph_pairs = list(zip(moistures, phs))
print(f"Moisture & pH Pairs (first 5): {moisture_ph_pairs[:5]}\n")

# ==========================================
# Part 2 - Comprehensions for Feature Engineering
# ==========================================
print("--- Part 2: Comprehensions ---")
# 4. List comprehension: (sensor_id, location) where soil moisture < 20
drought_risk = [(x["sensor_id"], x["location"]) for x in sensor_data if x["soil_moisture"] < 20]
print(f"Drought Risk Sensors (first 5 of {len(drought_risk)}): {drought_risk[:5]}")

# 5. Dictionary comprehension mapping location -> average temperature
locations = {x["location"] for x in sensor_data}
avg_temps = {
    loc: sum(x["temperature"] for x in sensor_data if x["location"] == loc) / 
         len([x["temperature"] for x in sensor_data if x["location"] == loc])
    for loc in locations
}
# Printing dictionary normally as locations are usually a small unique set
print(f"Average Temp by Location: {avg_temps}")

# 6. Set comprehension: unique sensor locations reporting abnormal pH (< 5.5 or > 7.5)
abnormal_ph_locations = {x["location"] for x in sensor_data if x["ph"] < 5.5 or x["ph"] > 7.5}
print(f"Locations with Abnormal pH: {abnormal_ph_locations}\n")

# ==========================================
# Part 3 - Generators for Streaming
# ==========================================
print("--- Part 3: Generators ---")
# 7. Generator function yielding one record at a time directly from the CSV
def stream_sensor_data(filepath):
    with open(filepath, mode='r') as file:
        reader = csv.DictReader(file)
        for row in reader:
            yield {
                "sensor_id": row["sensor_id"],
                "location": row["location"],
                "soil_moisture": int(row["soil_moisture"]),
                "temperature": float(row["temperature"]),
                "ph": float(row["ph"]),
                "timestamp": float(row["timestamp"])
            }

# 8. Generator expression yielding (sensor_id, soil_moisture)
csv_stream = stream_sensor_data(FILE_PATH)
irrigation_stream = ((x["sensor_id"], x["soil_moisture"]) for x in csv_stream)
print(f"First irrigation pair from stream: {next(irrigation_stream)}")

# 9. Compare memory usage
temps = [x["temperature"] for x in sensor_data] * 1000 # multiplied to simulate scale
list_comp_mem = sys.getsizeof([temp**2 for temp in temps])
gen_expr_mem = sys.getsizeof((temp**2 for temp in temps))

print(f"Memory used by List Comprehension: {list_comp_mem} bytes")
print(f"Memory used by Generator Expression: {gen_expr_mem} bytes\n")

# ==========================================
# Part 4 - Performance Analysis
# ==========================================
print("--- Part 4: Performance Analysis ---")
# 10. Benchmark calculating average soil moisture across 1M readings
large_data = [random.randint(0, 100) for _ in range(1_000_000)]

# For Loop
start = perf_counter()
total = 0
for val in large_data:
    total += val
avg_loop = total / len(large_data)
time_loop = perf_counter() - start

# Comprehension
start = perf_counter()
avg_comp = sum([val for val in large_data]) / len(large_data)
time_comp = perf_counter() - start

# Generator
start = perf_counter()
avg_gen = sum((val for val in large_data)) / len(large_data)
time_gen = perf_counter() - start

print(f"For Loop Time:    {time_loop:.4f}s")
print(f"List Comp Time:   {time_comp:.4f}s")
print(f"Generator Time:   {time_gen:.4f}s\n")

# ==========================================
# Part 5 - AI/DS Application
# ==========================================
print("--- Part 5: AI/DS Application ---")
# 12. Dictionary comprehension mapping sensor_id -> status
sensor_status = {
    x["sensor_id"]: "OK" if (20 <= x["soil_moisture"] <= 80 and 
                             x["temperature"] <= 35 and 
                             5.5 <= x["ph"] <= 7.5) 
    else "ALERT" 
    for x in sensor_data
}
# Only print the first 5 statuses by converting to a list of tuples first
print(f"Sensor Statuses (first 5): {dict(list(sensor_status.items())[:5])}") 

# 13. Generator pipeline that streams data directly from CSV -> filters -> batches
def alert_batch_pipeline(filepath, batch_size=100):
    batch = []
    for record in stream_sensor_data(filepath): 
        is_abnormal = not (20 <= record["soil_moisture"] <= 80 and 
                           record["temperature"] <= 35 and 
                           5.5 <= record["ph"] <= 7.5)
        
        if is_abnormal:
            batch.append({record["sensor_id"]: "ALERT"})
            
        if len(batch) == batch_size:
            yield batch
            batch = [] 
            
    if batch:
        yield batch

# Testing the pipeline
demo_pipeline = alert_batch_pipeline(FILE_PATH, batch_size=2)
try:
    print(f"First batch of streaming alerts: {next(demo_pipeline)}")
except StopIteration:
    print("No alerts found in the dataset.")