import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import plotly.express as px
from rl_agent import RLAgent
from network_env import NetworkEnvironment
from data_handler import DataHandler
from ansible_integration import AnsibleIntegration
from simulation import Simulation
import time

st.set_page_config(page_title="Network Automation Tool", layout="wide")

# Initialize components
if 'rl_agent' not in st.session_state:
    st.session_state.rl_agent = RLAgent()
if 'data_handler' not in st.session_state:
    st.session_state.data_handler = DataHandler()
if 'ansible' not in st.session_state:
    st.session_state.ansible = AnsibleIntegration()
if 'simulation' not in st.session_state:
    st.session_state.simulation = Simulation()
if 'devices' not in st.session_state:
    st.session_state.devices = [
        {'id': 1, 'name': 'Router1', 'ip': '192.168.1.1', 'type': 'Router', 'status': 'up', 'location': 'Main Office'},
        {'id': 2, 'name': 'Switch1', 'ip': '192.168.1.2', 'type': 'Switch', 'status': 'up', 'location': 'Main Office'},
        {'id': 3, 'name': 'Firewall1', 'ip': '192.168.1.3', 'type': 'Firewall', 'status': 'up', 'location': 'Main Office'},
        {'id': 4, 'name': 'Server1', 'ip': '192.168.1.10', 'type': 'Server', 'status': 'up', 'location': 'Data Center'}
    ]

st.title("AI-Driven Network Automation Tool")

# Sidebar for navigation
page = st.sidebar.selectbox("Choose a page", ["Dashboard", "Device Management", "RL Training", "Simulation", "Configuration", "Reports"])

if page == "Dashboard":
    st.header("Network Health Dashboard")

    # Real-time metrics
    col1, col2, col3, col4 = st.columns(4)
    devices_df = pd.DataFrame(st.session_state.devices)
    active_devices = len(devices_df[devices_df['status'] == 'up']) if not devices_df.empty else 0
    total_devices = len(devices_df) if not devices_df.empty else 0

    with col1:
        st.metric("Network Uptime", "99.8%", "0.2%")
    with col2:
        st.metric("Active Devices", active_devices, f"{len(devices_df)} total")
    with col3:
        st.metric("Issues Resolved", "127", "12")
    with col4:
        st.metric("Automation Rate", "85%", "3%")

    # Network topology visualization (placeholder)
    st.subheader("Network Topology")
    # Placeholder for network graph
    st.write("Network topology visualization would go here")

    # Recent actions
    st.subheader("Recent Automated Actions")
    device_names = [d['name'] for d in st.session_state.devices] if st.session_state.devices else ['Router1', 'Switch2', 'Firewall1', 'Server3']
    actions_df = pd.DataFrame({
        'Timestamp': pd.date_range(start='2023-01-01', periods=10, freq='h'),
        'Action': ['Config Update', 'Issue Resolution', 'Optimization', 'Monitoring', 'Alert Handling'] * 2,
        'Status': ['Success', 'Success', 'Pending', 'Success', 'Failed'] * 2,
        'Device': (device_names * 3)[:10]  # Repeat device names to fill 10 entries
    })
    st.dataframe(actions_df)

    # Performance trends
    st.subheader("Performance Trends")
    fig = px.line(x=np.arange(24), y=np.random.randn(24).cumsum(), title="Network Performance Over Time")
    st.plotly_chart(fig)

elif page == "Device Management":
    st.header("Device Management")

    # Device Statistics
    col1, col2, col3, col4 = st.columns(4)
    devices_df = pd.DataFrame(st.session_state.devices)
    with col1:
        st.metric("Total Devices", len(devices_df))
    with col2:
        st.metric("Active Devices", len(devices_df[devices_df['status'] == 'up']))
    with col3:
        st.metric("Device Types", devices_df['type'].nunique())
    with col4:
        st.metric("Locations", devices_df['location'].nunique())

    # Add New Device Section
    st.subheader("Add New Device")
    with st.expander("Add Device Form"):
        col1, col2 = st.columns(2)
        with col1:
            device_name = st.text_input("Device Name")
            device_ip = st.text_input("IP Address")
            device_type = st.selectbox("Device Type", ["Router", "Switch", "Firewall", "Server", "Access Point", "Load Balancer"])
        with col2:
            device_location = st.text_input("Location")
            device_status = st.selectbox("Status", ["up", "down", "maintenance"])
            device_description = st.text_area("Description (Optional)")

        if st.button("Add Device"):
            if device_name and device_ip and device_type:
                new_device = {
                    'id': max([d['id'] for d in st.session_state.devices]) + 1 if st.session_state.devices else 1,
                    'name': device_name,
                    'ip': device_ip,
                    'type': device_type,
                    'status': device_status,
                    'location': device_location,
                    'description': device_description
                }
                st.session_state.devices.append(new_device)
                st.success(f"Device '{device_name}' added successfully!")
                st.rerun()
            else:
                st.error("Please fill in all required fields (Name, IP, Type)")

    # Device List
    st.subheader("Device Inventory")
    if st.session_state.devices:
        devices_df = pd.DataFrame(st.session_state.devices)

        # Status color coding
        def color_status(val):
            color = 'green' if val == 'up' else 'red' if val == 'down' else 'orange'
            return f'background-color: {color}; color: white'

        styled_df = devices_df.style.map(color_status, subset=['status'])

        # Display devices with action buttons
        for idx, device in devices_df.iterrows():
            with st.expander(f"{device['name']} ({device['ip']}) - {device['type']}"):
                col1, col2, col3 = st.columns([2, 1, 1])
                with col1:
                    st.write(f"**Location:** {device['location']}")
                    st.write(f"**Status:** {device['status']}")
                    if 'description' in device and device['description']:
                        st.write(f"**Description:** {device['description']}")
                with col2:
                    new_status = st.selectbox(
                        f"Change Status for {device['name']}",
                        ["up", "down", "maintenance"],
                        index=["up", "down", "maintenance"].index(device['status']),
                        key=f"status_{device['id']}"
                    )
                    if new_status != device['status']:
                        if st.button(f"Update Status", key=f"update_{device['id']}"):
                            st.session_state.devices[idx]['status'] = new_status
                            st.success(f"Status updated for {device['name']}!")
                            st.rerun()
                with col3:
                    if st.button(f"Delete {device['name']}", key=f"delete_{device['id']}"):
                        st.session_state.devices.pop(idx)
                        st.success(f"Device '{device['name']}' deleted!")
                        st.rerun()

        # Summary table
        st.subheader("Device Summary")
        summary_df = devices_df.groupby(['type', 'status']).size().reset_index(name='count')
        st.dataframe(summary_df)
    else:
        st.info("No devices added yet. Use the form above to add your first device.")

elif page == "RL Training":
    st.header("Reinforcement Learning Training")

    if st.button("Start Training"):
        with st.spinner("Training RL Agent..."):
            # Train the RL agent
            st.session_state.rl_agent.train()
        st.success("Training completed!")

    if st.button("Evaluate Agent"):
        with st.spinner("Evaluating RL Agent..."):
            results = st.session_state.rl_agent.evaluate()
        st.write("Evaluation Results:", results)

elif page == "Simulation":
    st.header("Network Scenario Simulation")

    scenario = st.selectbox("Select Scenario", ["Normal Operation", "High Traffic", "Device Failure", "Configuration Drift", "Security Incident"])

    if st.button("Run Simulation"):
        with st.spinner(f"Running {scenario} simulation..."):
            results = st.session_state.simulation.run_scenario(scenario)
        st.success("Simulation completed!")
        st.write("Simulation Results:", results)

elif page == "Configuration":
    st.header("System Configuration")

    st.subheader("RL Parameters")
    learning_rate = st.slider("Learning Rate", 0.001, 0.1, 0.01)
    discount_factor = st.slider("Discount Factor", 0.8, 0.99, 0.95)
    exploration_rate = st.slider("Exploration Rate", 0.1, 0.5, 0.2)

    st.subheader("Network Thresholds")
    uptime_threshold = st.slider("Uptime Threshold (%)", 90, 100, 99)
    latency_threshold = st.slider("Latency Threshold (ms)", 1, 100, 50)
    bandwidth_threshold = st.slider("Bandwidth Threshold (%)", 50, 100, 80)

    if st.button("Save Configuration"):
        # Save configuration
        st.success("Configuration saved!")

elif page == "Reports":
    st.header("Reports and Logs")

    st.subheader("Automated Actions Report")
    # Generate and display report
    report_data = st.session_state.data_handler.generate_report()
    st.dataframe(report_data)

    st.subheader("RL Agent Decision Logs")
    logs = st.session_state.rl_agent.get_logs()
    st.text_area("Decision Logs", logs, height=300)

    if st.button("Export Report"):
        # Export functionality
        st.success("Report exported!")

# Footer
st.sidebar.markdown("---")
st.sidebar.write("Network Automation Tool v1.0")
st.sidebar.write("Powered by AI & Reinforcement Learning")