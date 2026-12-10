
import streamlit as st
import pandas as pd
import plotly.express as px

from sync_engine import SyncEngine


# ---------------- PAGE CONFIG ----------------

st.set_page_config(
    page_title="SYNCPULSE | Control Center",
    page_icon="⚡",
    layout="wide"
)


# ---------------- CUSTOM CSS ----------------

st.markdown("""
<style>
    .block-container {
        padding-top: 2rem;
        padding-bottom: 2rem;
    }

    .main-title {
        font-size: 38px;
        font-weight: 800;
        letter-spacing: 2px;
    }

    .subtitle {
        color: #888;
        font-size: 13px;
        letter-spacing: 2px;
    }

    div[data-testid="stMetric"] {
        background: rgba(128,128,128,0.08);
        padding: 18px;
        border-radius: 12px;
        border: 1px solid rgba(128,128,128,0.15);
    }
</style>
""", unsafe_allow_html=True)


# ---------------- INITIALIZE ENGINE ----------------

if "engine" not in st.session_state:
    st.session_state.engine = SyncEngine(buffer_capacity=10)

engine = st.session_state.engine


# ---------------- HEADER ----------------

st.markdown(
    '<div class="main-title">⚡ SYNCPULSE</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">REAL-TIME SENSOR DATA PROCESSING '
    '& SYNCHRONIZATION CONTROL CENTER</div>',
    unsafe_allow_html=True
)

st.divider()


# ---------------- CONTROL PANEL ----------------

col1, col2, col3 = st.columns([1, 1, 3])

with col1:
    if st.button(
        "▶ Start Simulation",
        use_container_width=True,
        disabled=engine.running
    ):
        engine.start()
        st.rerun()

with col2:
    if st.button(
        "■ Stop Simulation",
        use_container_width=True,
        disabled=not engine.running
    ):
        engine.stop()
        st.rerun()

with col3:
    if engine.running:
        st.success("SYSTEM ONLINE | Processing sensor data")
    else:
        st.info("SYSTEM IDLE | Waiting for simulation")


# ---------------- LIVE DASHBOARD ----------------

@st.fragment(run_every=1)
def live_dashboard():

    stats = engine.get_snapshot()
    buffer = stats["buffer"]

    st.subheader("System Overview")

    # KPI CARDS
    c1, c2, c3, c4 = st.columns(4)
    st.subheader("Performance Analytics")

    perf_cols = st.columns(3)

    with perf_cols[0]:
        st.metric(
            "Throughput",
            f"{stats['throughput']:.2f} readings/sec"
        )

    with perf_cols[1]:
        st.metric(
            "Elapsed Time",
            f"{stats['elapsed_time']:.1f} sec"
        )

    with perf_cols[2]:
        st.metric(
            "Buffer Utilization",
            f"{stats['buffer']['usage_percent']:.1f}%"
        )

    st.divider()

    c1.metric(
        "Active Sensors",
        f"{stats['active_sensors']} / 3"
    )

    c2.metric(
        "Active Servers",
        f"{stats['active_servers']} / 2"
    )

    c3.metric(
        "Buffer Usage",
        f"{buffer['usage_percent']:.1f}%"
    )

    c4.metric(
        "Data Processed",
        stats["total_consumed"]
    )

    st.divider()
        # LIVE SENSOR READINGS
    st.subheader("Live Sensor Readings")

    readings = stats["latest_readings"]

    sensor_cols = st.columns(3)

    for column, sensor_name in zip(
        sensor_cols,
        ["Temperature", "Humidity", "Air Quality"]
    ):
        reading = readings.get(sensor_name)

        with column:
            if reading:
                st.metric(
                    label=sensor_name,
                    value=f"{reading['value']} {reading['unit']}"
                )
                st.caption(
                    f"Last updated: {reading['timestamp']}"
                )
            else:
                st.metric(
                    label=sensor_name,
                    value="Waiting..."
                )

    st.divider()

        # SENSOR HISTORY GRAPH
    st.subheader("Sensor History")

    history = stats["sensor_history"]

    history_tabs = st.tabs([
        "Temperature",
        "Humidity",
        "Air Quality"
    ])

    sensor_names = [
        "Temperature",
        "Humidity",
        "Air Quality"
    ]

    for tab, sensor_name in zip(history_tabs, sensor_names):

        with tab:
            readings = history[sensor_name]

            if readings:
                df = pd.DataFrame(readings)

                fig = px.line(
                    df,
                    x="timestamp",
                    y="value",
                    title=f"{sensor_name} Trend",
                    markers=True
                )

                fig.update_layout(
                    xaxis_title="Time",
                    yaxis_title="Sensor Value",
                    template="plotly_dark"
                )

                st.plotly_chart(
                    fig,
                    use_container_width=True
                )

            else:
                st.info("Waiting for sensor readings...")

            # SYNCHRONIZATION STATUS
    st.subheader("Synchronization Status")

    sync_col1, sync_col2 = st.columns(2)

    with sync_col1:
        if stats["buffer_full"]:
            st.warning("BUFFER FULL — Producers may wait")
        else:
            st.success("BUFFER NOT FULL")

    with sync_col2:
        if stats["buffer_empty"]:
            st.info("BUFFER EMPTY — Consumers may wait")
        else:
            st.success("BUFFER CONTAINS DATA")


    # BUFFER VISUALIZATION
    st.subheader("Bounded Buffer Monitor")

    st.write(
        f"Occupied slots: {buffer['current_size']} / "
        f"{buffer['capacity']}"
    )

    slot_columns = st.columns(buffer["capacity"])

    for i, column in enumerate(slot_columns):

        with column:

            if i < buffer["current_size"]:
                st.markdown(
                    "<div style='background:#16A34A;"
                    "height:35px;border-radius:7px;"
                    "text-align:center;color:white;"
                    "padding-top:7px;'>FILLED</div>",
                    unsafe_allow_html=True
                )

            else:
                st.markdown(
                    "<div style='background:#64748b;"
                    "height:35px;border-radius:7px;"
                    "text-align:center;color:white;"
                    "padding-top:7px;'>EMPTY</div>",
                    unsafe_allow_html=True
                )

    st.progress(
        buffer["usage_percent"] / 100
    )

    st.caption(
        f"Available slots: {buffer['empty_slots']}"
    )

    st.divider()

    # PRODUCERS AND CONSUMERS
    left, right = st.columns(2)

    with left:

        st.subheader("🛰️ Sensor Producers")

        for sensor, count in stats["sensor_counts"].items():

            st.write(f"**{sensor}**")

            st.caption(f"Readings generated: {count}")

    with right:

        st.subheader("🖥️ Processing Servers")

        for i in range(2):

            server = f"Server {i + 1}"

            if engine.running:
                st.success(f"{server} | Running")
            else:
                st.info(f"{server} | Idle")

    st.divider()

    # SENSOR PRODUCTION CHART
    st.subheader("Sensor Production Analytics")

    chart_data = pd.DataFrame({
        "Sensor": list(stats["sensor_counts"].keys()),
        "Readings": list(stats["sensor_counts"].values())
    })

    fig = px.bar(
        chart_data,
        x="Sensor",
        y="Readings",
        color="Sensor",
        title="Total Readings Generated"
    )

    fig.update_layout(
        showlegend=False,
        template="plotly_dark",
        height=350
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

    st.divider()

    # ACTIVITY LOG
    st.subheader("System Activity Monitor")

    logs = stats["logs"]

    if logs:

        log_data = pd.DataFrame(logs[-15:])

        st.dataframe(
            log_data.iloc[::-1],
            use_container_width=True,
            hide_index=True
        )

    else:
        st.info("No system activity yet. Start the simulation.")


live_dashboard()


# ---------------- FOOTER ----------------

st.divider()

st.caption(
    "SYNCPULSE | Operating Systems Project | "
    "Producer-Consumer Synchronization"
)
