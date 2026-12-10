
import threading
import time
import random
from datetime import datetime
from collections import deque

from core.buffer import BoundedBuffer


class SyncEngine:

    def __init__(self, buffer_capacity=10):

        # Shared bounded buffer
        self.buffer = BoundedBuffer(buffer_capacity)

        # Controls the simulation
        self.stop_event = threading.Event()
        self.producers_done = threading.Event()

        # Protects statistics and logs
        self.stats_lock = threading.Lock()

        # Thread storage
        self.producer_threads = []
        self.consumer_threads = []

        # Statistics
        self.total_produced = 0
        self.total_consumed = 0
        self.start_time = None
        self.sensor_counts = {
            "Temperature": 0,
            "Humidity": 0,
            "Air Quality": 0
        }

        self.latest_reading={
            "Temperature": None,
            "Humidity": None,
            "Air Quality": None
        }

        self.sensor_history = {
            "Temperature": [],
            "Humidity": [],
            "Air Quality": []
        }

        # Recent activity log
        self.logs = deque(maxlen=100)

        self.running = False

    # Add activity to the log
    def add_log(self, message):

        timestamp = datetime.now().strftime("%H:%M:%S")

        with self.stats_lock:
            self.logs.append({
                "time": timestamp,
                "message": message
            })

    # Generate virtual sensor readings
    def generate_reading(self, sensor_name):

        if sensor_name == "Temperature":
            value = round(random.uniform(20, 40), 2)
            unit = "°C"

        elif sensor_name == "Humidity":
            value = round(random.uniform(30, 90), 2)
            unit = "%"

        else:
            value = round(random.uniform(50, 200), 2)
            unit = "AQI"

        return {
            "sensor": sensor_name,
            "value": value,
            "unit": unit,
            "timestamp": datetime.now().strftime("%H:%M:%S")
        }

    # Producer thread
    def producer(self, sensor_name, interval):

        self.add_log(f"{sensor_name} sensor started")

        while not self.stop_event.is_set():

            reading = self.generate_reading(sensor_name)

            inserted = self.buffer.put(reading, timeout=0.2)

            if inserted:

                with self.stats_lock:
                    self.total_produced += 1
                    self.sensor_counts[sensor_name] += 1
                    self.latest_reading[sensor_name] = reading
                    self.sensor_history[sensor_name].append(reading.copy())

                    if len(self.sensor_history[sensor_name]) > 60:
                        self.sensor_history[sensor_name]=self.sensor_history[sensor_name][-60:]

                self.add_log(
                    f"{sensor_name} produced {reading['value']} {reading['unit']}"
                )

            else:
                self.add_log(
                    f"{sensor_name} waiting: buffer full"
                )

            self.stop_event.wait(interval)

        self.add_log(f"{sensor_name} sensor stopped")

    # Consumer thread
    def consumer(self, server_name):

        self.add_log(f"{server_name} started")

        while True:

            data = self.buffer.get(timeout=0.2)

            if data is None:

                if (
                    self.producers_done.is_set()
                    and self.buffer.get_status()["current_size"] == 0
                ):
                    break

                continue

            # Simulate server processing time
            self.add_log(
                f"{server_name} processing {data['sensor']} data"
            )

            time.sleep(random.uniform(0.4, 0.9))

            with self.stats_lock:
                self.total_consumed += 1

            self.add_log(
                f"{server_name} processed {data['sensor']} data"
            )

        self.add_log(f"{server_name} stopped")

    # Start simulation
    def start(self):

        if self.running:
            return
        self.start_time = time.time()
        self.stop_event.clear()
        self.producers_done.clear()
        self.running = True

        # Three virtual sensors
        sensors = [
            ("Temperature", 0.8),
            ("Humidity", 1.2),
            ("Air Quality", 0.6)
        ]

        for name, interval in sensors:

            thread = threading.Thread(
                target=self.producer,
                args=(name, interval),
                name=f"{name}-Producer"
            )

            self.producer_threads.append(thread)
            thread.start()

        # Two processing servers
        for i in range(2):

            server_name = f"Server {i + 1}"

            thread = threading.Thread(
                target=self.consumer,
                args=(server_name,),
                name=server_name
            )

            self.consumer_threads.append(thread)
            thread.start()

        self.add_log("SYNCPULSE simulation started")

    # Stop simulation safely
    def stop(self):

        if not self.running:
            return

        self.stop_event.set()

        # First stop all producers
        for thread in self.producer_threads:
            thread.join()

        # Tell consumers no more data will arrive
        self.producers_done.set()

        # Allow consumers to finish remaining data
        for thread in self.consumer_threads:
            thread.join()

        self.producer_threads.clear()
        self.consumer_threads.clear()

        self.running = False

        self.add_log("SYNCPULSE simulation stopped")

    # Get dashboard information
    def get_snapshot(self):

     with self.stats_lock:

        elapsed_time = (
            time.time() - self.start_time
            if self.start_time is not None else 0
        )

        stats = {
            "total_produced": self.total_produced,
            "total_consumed": self.total_consumed,

            "elapsed_time": elapsed_time,
            "throughput": self.total_consumed / max(elapsed_time, 1),

            "sensor_counts": self.sensor_counts.copy(),

            "latest_readings": {
                name: reading.copy() if reading is not None else None
                for name, reading in self.latest_reading.items()
            },

            "sensor_history": {
                name: [reading.copy() for reading in history]
                for name, history in self.sensor_history.items()
            },

            "logs": list(self.logs),
            "running": self.running,
            "buffer_full": self.buffer.get_status()["current_size"] == self.buffer.capacity,
            "buffer_empty":self.buffer.get_status()["current_size"] == 0,
            
        }

        stats["buffer"] = self.buffer.get_status()

        stats["active_sensors"] = sum(
            1 for sensor in self.producer_threads if sensor.is_alive()
        )

        stats["active_servers"] = sum(
            1 for server in self.consumer_threads if server.is_alive()
        )

        return stats
    