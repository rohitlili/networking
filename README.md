# AI-Driven Network Automation Tool

This is an AI-driven network automation tool that leverages reinforcement learning (RL) agents to automate network configurations and issue resolutions. The tool provides self-healing capabilities for network management.

## Features

### 1. Reinforcement Learning Agent
- Implements PPO (Proximal Policy Optimization) algorithm
- Learns optimal network management strategies
- Adapts to changing network conditions

### 2. Network Environment Simulation
- Custom Gym environment simulating network states
- State space: uptime, latency, bandwidth usage, active devices, error rate
- Action space: do nothing, reconfigure, restart device, optimize routing, trigger Ansible playbook

### 3. Ansible Integration
- Seamless integration with Ansible for configuration management
- Pre-defined playbooks for common network tasks
- Automated playbook execution based on RL agent decisions

### 4. Data Handling
- Historical network performance data analysis
- Real-time data integration (simulated Cisco API calls)
- Performance metrics calculation and reporting

### 5. Streamlit Dashboard
- Interactive web interface for network administrators
- Real-time network health visualization
- RL training and evaluation controls
- Configuration management interface

### 6. Simulation and Testing
- Multiple network scenario simulations (normal operation, high traffic, device failure, etc.)
- Performance analysis and validation
- Success rate measurement for automated actions

## Installation

1. Clone the repository:
```bash
git clone <repository-url>
cd network-automation-tool
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Run the application:
```bash
streamlit run app.py
```

## Usage

### Dashboard
- View real-time network metrics and health status
- Monitor recent automated actions
- Analyze performance trends

### RL Training
- Train the RL agent on simulated network scenarios
- Evaluate agent performance
- View training logs and decision history

### Simulation
- Run various network scenario simulations
- Analyze simulation results and performance metrics
- Validate RL agent effectiveness

### Configuration
- Adjust RL parameters (learning rate, discount factor, exploration rate)
- Set network performance thresholds
- Configure automation parameters

### Reports
- Generate comprehensive reports on automated actions
- View RL agent decision logs
- Export reports for documentation

## Architecture

### Components

1. **app.py**: Main Streamlit application
2. **rl_agent.py**: Reinforcement learning agent implementation
3. **network_env.py**: Custom Gym environment for network simulation
4. **data_handler.py**: Data management and API integration
5. **ansible_integration.py**: Ansible playbook execution
6. **simulation.py**: Network scenario simulation

### Data Flow

1. Network data is collected from historical logs and real-time APIs
2. RL agent analyzes current network state
3. Agent makes decisions based on learned policies
4. Actions trigger Ansible playbooks for configuration changes
5. Feedback loop provides rewards for successful resolutions
6. Continuous learning improves agent performance

## Configuration

### RL Parameters
- **Learning Rate**: Controls how quickly the agent learns (0.001 - 0.1)
- **Discount Factor**: Importance of future rewards (0.8 - 0.99)
- **Exploration Rate**: Balance between exploration and exploitation (0.1 - 0.5)

### Network Thresholds
- **Uptime Threshold**: Minimum acceptable uptime percentage
- **Latency Threshold**: Maximum acceptable latency in milliseconds
- **Bandwidth Threshold**: Maximum acceptable bandwidth usage percentage

## Simulation Scenarios

1. **Normal Operation**: Baseline network performance
2. **High Traffic**: Increased load and latency
3. **Device Failure**: Simulated hardware failures
4. **Configuration Drift**: Gradual configuration changes
5. **Security Incident**: Simulated security breaches

## Future Enhancements

- Integration with real Cisco APIs
- Advanced ML models for anomaly detection
- Multi-agent systems for complex networks
- Predictive maintenance capabilities
- Integration with additional network vendors

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests if applicable
5. Submit a pull request

## License

This project is licensed under the MIT License - see the LICENSE file for details.