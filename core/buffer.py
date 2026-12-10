
from collections import deque
from threading import Lock, Semaphore


class BoundedBuffer:

    def __init__(self, capacity=10):

        self.capacity = capacity

        # Shared FIFO queue
        self.buffer = deque()

        # Mutex for mutual exclusion
        self.mutex = Lock()

        # Semaphore for available empty slots
        self.empty = Semaphore(capacity)

        # Semaphore for available filled slots
        self.full = Semaphore(0)

    # Producer inserts data into buffer
    def put(self, item, timeout=0.2):

        # Wait for an empty slot
        if not self.empty.acquire(timeout=timeout):
            return False

        # Critical section
        with self.mutex:
            self.buffer.append(item)

        # Notify consumer that data is available
        self.full.release()

        return True

    # Consumer removes data from buffer
    def get(self, timeout=0.2):

        # Wait for available data
        if not self.full.acquire(timeout=timeout):
            return None

        # Critical section
        with self.mutex:
            item = self.buffer.popleft()

        # Notify producer that a slot is available
        self.empty.release()

        return item

    # Return current buffer information
    def get_status(self):

        with self.mutex:

            current_size = len(self.buffer)

            return {
                "capacity": self.capacity,
                "current_size": current_size,
                "empty_slots": self.capacity - current_size,
                "usage_percent": (
                    current_size / self.capacity
                ) * 100
            }
