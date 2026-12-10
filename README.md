# SYNCPULSE
### Real-Time Producer–Consumer Synchronization and Monitoring System

**SYNCPULSE** is a software-based Operating Systems project that demonstrates process synchronization, multithreading, bounded-buffer management and real-time monitoring through an interactive dashboard.

## 1. Problem Statement

In concurrent systems, multiple producers and consumers may access shared resources simultaneously. Without proper synchronization, this can cause race conditions, buffer overflow, buffer underflow and inconsistent data processing.

SYNCPULSE demonstrates how these problems can be managed using synchronization mechanisms and a bounded buffer.

## 2. Project Objectives

- Implement the Producer–Consumer problem.
- Demonstrate thread synchronization using locks and semaphores.
- Manage shared resources using a bounded buffer.
- Simulate multiple virtual sensors.
- Process sensor readings using multiple consumer threads.
- Monitor system activity through a real-time dashboard.
- Analyse throughput and buffer utilization.

## 3. System Architecture
```mermaid
flowchart TD
    A[Sensor Producers] --> B[Bounded Buffer]
    B --> C[Consumer Servers]
    C --> D[Processed Sensor Data]
    D --> E[Streamlit Dashboard]
```

## 4. Technologies Used

| Technology | Purpose |
|---|---|
| Python 3.11 | Core implementation |
| Threading | Concurrent execution |
| Semaphore | Buffer synchronization |
| Lock / Mutex | Mutual exclusion |
| Streamlit | Interactive dashboard |
| Pandas | Sensor data handling |
| Plotly | Interactive visualizations |

## 5. Key Features

- Three simulated sensor producers.
- Two concurrent consumer servers.
- FIFO bounded buffer with configurable capacity.
- Thread-safe data insertion and retrieval.
- Live sensor readings.
- Historical sensor line graphs.
- Sensor production comparison chart.
- Buffer occupancy monitoring.
- Buffer-full and buffer-empty indicators.
- Throughput and elapsed-time analytics.
- Graceful shutdown and buffer draining.

## 6. Operating System Concepts Demonstrated

- Producer–Consumer problem
- Process and thread synchronization
- Critical sections
- Mutual exclusion
- Semaphores
- Race-condition prevention
- Bounded-buffer problem
- Concurrent execution
- Resource management

## 7. Project Structure

```text
SYNCPULSE/
│
├── app.py
├── sync_engine.py
├── config.py
├── requirements.txt
├── README.md
├── test_engine.py
├── test_buffer.py
│
├── core/
│   ├── __init__.py
│   └── buffer.py
│
└── ui/
    └── __init__.py
```

## 8. Installation and Execution

### Step 1: Clone the repository

```bash
git clone <YOUR_GITHUB_REPOSITORY_URL>
cd SYNCPULSE
```

### Step 2: Create a virtual environment

```bash
python -m venv .venv
```

### Step 3: Activate the environment

Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

### Step 4: Install dependencies

```bash
pip install -r requirements.txt
```

### Step 5: Launch the dashboard

```bash
python -m streamlit run app.py
```

Open the local URL displayed in the terminal.

## 9. Testing

Run the following commands:

```bash
python test_buffer.py
python test_engine.py
python -m compileall -q .
```

The tests validate buffer behaviour, concurrent processing and Python syntax.

## 10. Future Scope

- Configurable producer and consumer counts.
- Adjustable buffer capacity.
- Advanced scheduling algorithms.
- Sensor failure simulation.
- Performance comparison under different workloads.
- Historical performance reports.
- Database integration for persistent readings.

## 11. Conclusion

SYNCPULSE provides an interactive demonstration of fundamental Operating Systems synchronization concepts. It combines concurrent programming with real-time visualization to make the Producer–Consumer problem easier to understand, test and demonstrate.

**Project Domain:** Operating Systems  
**Project Type:** Software-based Simulation and Monitoring System

[def]: image.png