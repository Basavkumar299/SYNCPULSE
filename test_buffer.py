
from core.buffer import BoundedBuffer

# Create buffer with capacity 3
buffer = BoundedBuffer(capacity=3)

# Produce three items
buffer.put("Temperature: 28.5 C")
buffer.put("Humidity: 65%")
buffer.put("Air Quality: 120 AQI")

print("After producing:")
print(buffer.get_status())

# Consume one item
data = buffer.get()

print("\nConsumed data:")
print(data)

print("\nBuffer status after consuming:")
print(buffer.get_status())
