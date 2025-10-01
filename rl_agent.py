import gymnasium as gym
import numpy as np
from stable_baselines3 import PPO
from stable_baselines3.common.env_util import make_vec_env
from stable_baselines3.common.callbacks import BaseCallback
import pandas as pd
from network_env import NetworkEnvironment

class TrainingCallback(BaseCallback):
    def __init__(self, verbose=0):
        super(TrainingCallback, self).__init__(verbose)

    def _on_step(self) -> bool:
        if self.n_calls % 1000 == 0:
            print(f"Step {self.n_calls}: Mean reward = {self.locals['rewards'].mean():.4f}")
        return True

class RLAgent:
    def __init__(self):
        self.env = NetworkEnvironment()
        self.model = PPO("MlpPolicy", self.env, verbose=1)
        self.logs = []

    def train(self, total_timesteps=10000):
        callback = TrainingCallback()
        self.model.learn(total_timesteps=total_timesteps, callback=callback)

    def evaluate(self, num_episodes=10):
        # Use a fresh vectorized environment for evaluation so we don't mix APIs
        eval_env = make_vec_env(lambda: NetworkEnvironment(), n_envs=1)
        episode_rewards = []
        try:
            for _ in range(num_episodes):
                obs = eval_env.reset()
                done = [False]
                episode_reward = 0.0
                while not done[0]:
                    # model.predict expects observations in the same shape as the VecEnv provides
                    action, _ = self.model.predict(obs, deterministic=True)
                    obs, rewards, dones, infos = eval_env.step(action)
                    # rewards/dones are arrays because of VecEnv
                    episode_reward += float(rewards[0])
                    done = dones
                episode_rewards.append(episode_reward)
        finally:
            try:
                eval_env.close()
            except Exception:
                pass

        return {
            "mean_reward": np.mean(episode_rewards),
            "std_reward": np.std(episode_rewards),
            "min_reward": np.min(episode_rewards),
            "max_reward": np.max(episode_rewards)
        }

    def predict_action(self, state):
        # Accept either a raw observation or a batch; ensure correct shape for predict()
        # If a single observation (1D), add batch dimension
        obs = state
        if isinstance(state, tuple):
            # if someone accidentally passes (obs, info), extract obs
            obs = state[0]
        obs = np.array(obs)
        if obs.ndim == 1:
            obs = obs[None, ...]

        action, _ = self.model.predict(obs, deterministic=True)
        # Return single action if batch of 1
        returned_action = int(action[0]) if hasattr(action, '__len__') else int(action)
        self.logs.append(f"State: {state}, Action: {returned_action}")
        return returned_action

    def get_logs(self):
        return "\n".join(self.logs[-100:])  # Return last 100 logs