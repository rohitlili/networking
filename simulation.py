import numpy as np
import pandas as pd
from datetime import datetime, timedelta
import random

class Simulation:
    def __init__(self):
        self.scenarios = {
            'Normal Operation': self.simulate_normal_operation,
            'High Traffic': self.simulate_high_traffic,
            'Device Failure': self.simulate_device_failure,
            'Configuration Drift': self.simulate_config_drift,
            'Security Incident': self.simulate_security_incident
        }

    def run_scenario(self, scenario_name, duration_hours=24):
        """
        Run a specific network scenario simulation
        """
        if scenario_name not in self.scenarios:
            raise ValueError(f"Unknown scenario: {scenario_name}")

        scenario_func = self.scenarios[scenario_name]
        results = scenario_func(duration_hours)

        # Analyze results
        analysis = self.analyze_simulation_results(results)

        return {
            'scenario': scenario_name,
            'duration': duration_hours,
            'data': results,
            'analysis': analysis
        }

    def simulate_normal_operation(self, duration_hours):
        """
        Simulate normal network operation
        """
        timestamps = pd.date_range(start=datetime.now(), periods=duration_hours, freq='H')
        data = []

        for timestamp in timestamps:
            data.append({
                'timestamp': timestamp,
                'uptime': np.random.normal(0.995, 0.005),
                'latency': np.random.normal(20, 5),
                'bandwidth_usage': np.random.normal(0.6, 0.1),
                'active_devices': np.random.normal(240, 5),
                'error_rate': np.random.normal(0.02, 0.01),
                'issues': []
            })

        return pd.DataFrame(data)

    def simulate_high_traffic(self, duration_hours):
        """
        Simulate high traffic scenario
        """
        timestamps = pd.date_range(start=datetime.now(), periods=duration_hours, freq='H')
        data = []

        for i, timestamp in enumerate(timestamps):
            # Gradually increase traffic over time
            traffic_multiplier = 1 + (i / duration_hours) * 0.5

            data.append({
                'timestamp': timestamp,
                'uptime': np.random.normal(0.98, 0.01),
                'latency': np.random.normal(50 * traffic_multiplier, 10),
                'bandwidth_usage': min(0.95, np.random.normal(0.8 * traffic_multiplier, 0.05)),
                'active_devices': np.random.normal(245, 3),
                'error_rate': np.random.normal(0.05 * traffic_multiplier, 0.02),
                'issues': ['high_latency', 'bandwidth_overload'] if traffic_multiplier > 1.3 else []
            })

        return pd.DataFrame(data)

    def simulate_device_failure(self, duration_hours):
        """
        Simulate device failure scenario
        """
        timestamps = pd.date_range(start=datetime.now(), periods=duration_hours, freq='H')
        data = []
        failure_start = duration_hours // 2
        failure_duration = 4  # 4 hours

        for i, timestamp in enumerate(timestamps):
            if failure_start <= i < failure_start + failure_duration:
                # Device failure period
                data.append({
                    'timestamp': timestamp,
                    'uptime': np.random.normal(0.85, 0.05),
                    'latency': np.random.normal(200, 50),
                    'bandwidth_usage': np.random.normal(0.3, 0.1),
                    'active_devices': np.random.normal(220, 10),
                    'error_rate': np.random.normal(0.3, 0.1),
                    'issues': ['device_failure', 'connectivity_loss']
                })
            else:
                # Normal operation
                data.append({
                    'timestamp': timestamp,
                    'uptime': np.random.normal(0.995, 0.005),
                    'latency': np.random.normal(20, 5),
                    'bandwidth_usage': np.random.normal(0.6, 0.1),
                    'active_devices': np.random.normal(240, 5),
                    'error_rate': np.random.normal(0.02, 0.01),
                    'issues': []
                })

        return pd.DataFrame(data)

    def simulate_config_drift(self, duration_hours):
        """
        Simulate configuration drift scenario
        """
        timestamps = pd.date_range(start=datetime.now(), periods=duration_hours, freq='H')
        data = []
        drift_start = duration_hours // 3

        for i, timestamp in enumerate(timestamps):
            if i >= drift_start:
                # Configuration drift effects
                data.append({
                    'timestamp': timestamp,
                    'uptime': np.random.normal(0.97, 0.01),
                    'latency': np.random.normal(35, 8),
                    'bandwidth_usage': np.random.normal(0.65, 0.08),
                    'active_devices': np.random.normal(238, 4),
                    'error_rate': np.random.normal(0.04, 0.015),
                    'issues': ['config_drift'] if random.random() < 0.3 else []
                })
            else:
                # Normal operation
                data.append({
                    'timestamp': timestamp,
                    'uptime': np.random.normal(0.995, 0.005),
                    'latency': np.random.normal(20, 5),
                    'bandwidth_usage': np.random.normal(0.6, 0.1),
                    'active_devices': np.random.normal(240, 5),
                    'error_rate': np.random.normal(0.02, 0.01),
                    'issues': []
                })

        return pd.DataFrame(data)

    def simulate_security_incident(self, duration_hours):
        """
        Simulate security incident scenario
        """
        timestamps = pd.date_range(start=datetime.now(), periods=duration_hours, freq='H')
        data = []
        incident_start = duration_hours // 4
        incident_duration = 2  # 2 hours

        for i, timestamp in enumerate(timestamps):
            if incident_start <= i < incident_start + incident_duration:
                # Security incident period
                data.append({
                    'timestamp': timestamp,
                    'uptime': np.random.normal(0.9, 0.03),
                    'latency': np.random.normal(150, 30),
                    'bandwidth_usage': np.random.normal(0.9, 0.05),
                    'active_devices': np.random.normal(235, 8),
                    'error_rate': np.random.normal(0.25, 0.05),
                    'issues': ['security_incident', 'unauthorized_access', 'traffic_anomaly']
                })
            else:
                # Normal operation
                data.append({
                    'timestamp': timestamp,
                    'uptime': np.random.normal(0.995, 0.005),
                    'latency': np.random.normal(20, 5),
                    'bandwidth_usage': np.random.normal(0.6, 0.1),
                    'active_devices': np.random.normal(240, 5),
                    'error_rate': np.random.normal(0.02, 0.01),
                    'issues': []
                })

        return pd.DataFrame(data)

    def analyze_simulation_results(self, results_df):
        """
        Analyze simulation results and provide insights
        """
        analysis = {
            'avg_uptime': results_df['uptime'].mean(),
            'max_latency': results_df['latency'].max(),
            'avg_bandwidth_usage': results_df['bandwidth_usage'].mean(),
            'total_issues': sum(len(issues) for issues in results_df['issues']),
            'unique_issue_types': set(issue for issues in results_df['issues'] for issue in issues),
            'uptime_std': results_df['uptime'].std(),
            'latency_std': results_df['latency'].std(),
            'bandwidth_std': results_df['bandwidth_usage'].std()
        }

        # Calculate performance degradation periods
        low_uptime_periods = len(results_df[results_df['uptime'] < 0.95])
        high_latency_periods = len(results_df[results_df['latency'] > 100])
        high_bandwidth_periods = len(results_df[results_df['bandwidth_usage'] > 0.8])

        analysis.update({
            'low_uptime_periods': low_uptime_periods,
            'high_latency_periods': high_latency_periods,
            'high_bandwidth_periods': high_bandwidth_periods,
            'degradation_percentage': (low_uptime_periods + high_latency_periods + high_bandwidth_periods) / len(results_df) * 100
        })

        return analysis