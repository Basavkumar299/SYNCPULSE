
# SYNCPULSE — System Architecture

```mermaid
flowchart TD
    A[Streamlit Dashboard] --> B[SyncEngine]

    B --> C[Temperature Producer]
    B --> D[Humidity Producer]
    B --> E[Air Quality Producer]

    C --> F[Bounded Buffer]
    D --> F
    E --> F

    F --> G[Consumer / Server 1]
    F --> H[Consumer / Server 2]

    F --- I[Synchronization Mechanisms]
    I --- J[Mutex Lock]
    I --- K[Empty Semaphore]
    I --- L[Full Semaphore]

    G --> M[Statistics and Logs]
    H --> M

    M --> A
```

## Main Components

- **Producers:** Generate simulated sensor readings.
- **Bounded Buffer:** Temporarily stores readings with a fixed capacity.
- **Semaphores:** Control access to empty and filled buffer slots.
- **Mutex Lock:** Protects shared data from simultaneous access.
- **Consumers:** Retrieve and process sensor readings.
- **Dashboard:** Displays live readings, graphs, logs and performance metrics.
```
