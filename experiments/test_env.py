import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))
from environment.traffic_env import TrafficEnv
import random

env = TrafficEnv()

env.start()

for step in range(50):

    action = random.randint(0, 1)

    state, reward = env.step(action)

    print("Step:", step)
    print("State:", state)
    print("Reward:", reward)

env.close()