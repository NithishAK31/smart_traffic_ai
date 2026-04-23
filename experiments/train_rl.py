import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

import torch
import torch.nn as nn
import torch.optim as optim
import numpy as np
import random
import matplotlib.pyplot as plt

from environment.traffic_env import TrafficEnv


class DQN(nn.Module):

    def __init__(self):
        super(DQN, self).__init__()

        self.model = nn.Sequential(
            nn.Linear(4, 32),
            nn.ReLU(),
            nn.Linear(32, 32),
            nn.ReLU(),
            nn.Linear(32, 2)
        )

    def forward(self, x):
        return self.model(x)


env = TrafficEnv()

model = DQN()
optimizer = optim.Adam(model.parameters(), lr=0.001)
loss_fn = nn.MSELoss()

gamma = 0.9
epsilon = 1.0

episodes = 50
episode_rewards = []
episode_waiting = []


for episode in range(episodes):

    print("Episode:", episode)

    env.start()

    state = env.get_state()

    total_reward = 0
    total_waiting = 0

    for step in range(50):

        if random.random() < epsilon:
            action = random.randint(0,1)
        else:
            with torch.no_grad():
                state_tensor = torch.FloatTensor(state)
                q_values = model(state_tensor)
                action = torch.argmax(q_values).item()

        next_state, reward, waiting_time = env.step(action)
        total_waiting += waiting_time

        total_reward += reward

        state_tensor = torch.FloatTensor(state)
        next_state_tensor = torch.FloatTensor(next_state)

        q_values = model(state_tensor)

        with torch.no_grad():
            next_q = model(next_state_tensor)

        target = q_values.clone()
        target[action] = reward + gamma * torch.max(next_q)

        loss = loss_fn(q_values, target)

        optimizer.zero_grad()
        loss.backward()
        optimizer.step()

        state = next_state

    env.close()

    epsilon *= 0.95

    print("Total reward:", total_reward)
    episode_rewards.append(total_reward)
    episode_waiting.append(total_waiting)
    print("Episode rewards so far:", episode_rewards)
    # print("Episode waiting times so far:", episode_waiting)

# import numpy as np

plt.figure(figsize=(8,5))

# original rewards
plt.plot(episode_rewards, marker='o', label="Reward")

# moving average
window = 3
moving_avg = np.convolve(episode_rewards, np.ones(window)/window, mode='valid')

plt.plot(range(window-1, len(episode_rewards)), moving_avg,
        color='red', linewidth=2, label="Moving Average")

plt.xlabel("Episode")
plt.ylabel("Total Reward")
plt.title("RL Traffic Signal Learning")

plt.legend()
plt.grid(True)

plt.show()
# ..........................2nd graph
plt.figure(figsize=(8,5))

plt.plot(episode_waiting, marker='o', color='green')

plt.xlabel("Episode")
plt.ylabel("Total Waiting Time")
plt.title("Traffic Waiting Time per Episode")

plt.legend()
plt.grid(True)
plt.show()