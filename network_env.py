import gymnasium as gym
import numpy as np

class NetworkEnvironment(gym.Env):
    def __init__(self):
        super(NetworkEnvironment, self).__init__()

        # Define state space: [uptime, latency, bandwidth_usage, active_devices, error_rate]
        self.observation_space = gym.spaces.Box(low=0, high=1, shape=(5,), dtype=np.float32)

        # Define action space: [0: do nothing, 1: reconfigure, 2: restart device, 3: optimize routing, 4: trigger ansible playbook]
        self.action_space = gym.spaces.Discrete(5)

        self.state = np.array([0.99, 0.1, 0.7, 0.8, 0.05])  # Initial state
        self.max_steps = 100
        self.current_step = 0

    def reset(self, seed=None, options=None):
        super().reset(seed=seed)
        self.state = np.array([0.99, 0.1, 0.7, 0.8, 0.05])
        self.current_step = 0
        return self.state, {}

    def step(self, action):
        self.current_step += 1

        # Simulate network dynamics based on action
        if action == 0:  # Do nothing
            reward = -0.1
        elif action == 1:  # Reconfigure
            self.state[1] -= 0.05  # Reduce latency
            self.state[4] -= 0.02  # Reduce error rate
            reward = 0.5
        elif action == 2:  # Restart device
            self.state[0] += 0.02  # Improve uptime
            self.state[4] -= 0.03  # Reduce error rate
            reward = 0.3
        elif action == 3:  # Optimize routing
            self.state[2] -= 0.1  # Reduce bandwidth usage
            self.state[1] -= 0.03  # Reduce latency
            reward = 0.4
        elif action == 4:  # Trigger ansible playbook
            self.state[0] += 0.05  # Improve uptime
            self.state[4] -= 0.05  # Reduce error rate
            reward = 0.8

        # Add some randomness to simulate real network behavior
        self.state += np.random.normal(0, 0.01, size=self.state.shape)
        self.state = np.clip(self.state, 0, 1)

        # Calculate reward based on network health
        health_score = np.mean(self.state[:4]) - self.state[4]  # High uptime, low latency/bandwidth/error
        reward += health_score * 0.1

        done = self.current_step >= self.max_steps or self.state[4] > 0.5  # Episode ends if too many errors

        return self.state, reward, done, False, {}