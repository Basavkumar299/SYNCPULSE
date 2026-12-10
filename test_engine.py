
from sync_engine import SyncEngine
import time

# Create simulation engine
engine = SyncEngine(buffer_capacity=10)

print("\n===== SYNCPULSE TEST STARTED =====")

# Start all producer and consumer threads
engine.start()

# Allow simulation to run for 8 seconds
time.sleep(8)

# Stop simulation safely
engine.stop()

# Get final statistics
stats = engine.get_snapshot()

print("\n===== FINAL RESULTS =====")

print("Total Produced:", stats["total_produced"])
print("Total Consumed:", stats["total_consumed"])

print("\nSensor-wise Production:")

for sensor, count in stats["sensor_counts"].items():
    print(sensor, ":", count)

print("\nBuffer Status:")
print(stats["buffer"])

print("\nRecent Activity:")

for log in stats["logs"][-10:]:
    print(log["time"], "-", log["message"])

print("\n===== TEST COMPLETED =====")
