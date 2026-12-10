# SYNCPULSE — Technical Documentation

## 1. Project Overview
SYNCPULSE is a real-time Producer–Consumer synchronization simulator developed using Python and Streamlit. It demonstrates how multiple producer threads generate sensor readings and how consumer threads process them through a shared bounded buffer.

## 2. System Architecture

The system consists of four major components:

- **Sensor Producers:** Three independent threads generate Temperature, Humidity, and Air Quality readings.
- **Bounded Buffer:** A shared FIFO buffer temporarily stores generated readings.
- **Consumer Servers:** Two consumer threads retrieve and process readings.
- **Streamlit Dashboard:** Displays live sensor readings, graphs, buffer status, and performance metrics.

## 3. Operating System Concepts Implemented

### 3.1 Multithreading
Multiple producer and consumer threads execute concurrently.

### 3.2 Producer–Consumer Problem
Producers generate data while consumers retrieve data from a shared buffer.

### 3.3 Semaphore
Two semaphores control buffer access:
- Empty semaphore tracks available buffer slots.
- Full semaphore tracks available items.

### 3.4 Mutual Exclusion
A Lock protects shared data and prevents simultaneous unsafe modifications.

### 3.5 Bounded Buffer
The buffer has a fixed capacity and follows FIFO (First In, First Out) order.

### 3.6 Graceful Shutdown
The system stops producers and allows consumers to process remaining buffered items before shutting down.

## 4. Sensor Configuration

| Sensor | Generation Interval | Reading Range |
|---|---:|---:|
| Temperature | 0.8 seconds | 20–40 °C |
| Humidity | 1.2 seconds | 30–90 % |
| Air Quality | 0.6 seconds | 50–200 AQI |

## 5. Performance Monitoring

The dashboard monitors:
- Total readings produced
- Total readings consumed
- Throughput (readings per second)
- Elapsed execution time
- Buffer utilization
- Active producer and consumer threads

## 6. Technologies Used

- Python
- Threading
- Collections (deque)
- Semaphores and Locks
- Streamlit
- Pandas
- Plotly

## 7. Testing and Validation

The project was validated using:
- `test_buffer.py` — tests bounded buffer behaviour.
- `test_engine.py` — tests producer and consumer execution.
- `python -m compileall -q .` — checks Python files for syntax errors.

## 8. Limitations

- Sensor readings are simulated rather than collected from physical sensors.
- The system runs locally.
- The dashboard is intended for demonstration and educational purposes.

## 9. Future Enhancements

- Add configurable buffer capacity.
- Allow users to change the number of producers and consumers.
- Introduce priority-based scheduling.
- Add database storage for historical readings.
- Implement additional synchronization algorithms.

## 10. Conclusion

SYNCPULSE demonstrates practical Operating Systems concepts through a real-time simulation. It provides a visual way to understand multithreading, synchronization, mutual exclusion, and bounded-buffer management.
