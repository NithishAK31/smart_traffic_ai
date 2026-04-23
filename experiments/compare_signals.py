import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

import numpy as np
from environment.traffic_env import TrafficEnv

env = TrafficEnv()

episodes = 5

ai_wait = []
fixed_wait = []

# AI CONTROL
for episode in range(episodes):

    env.start()

    state = env.get_state()

    total_wait = 0

    for step in range(50):

        action = np.random.randint(0,2)

        next_state, reward, waiting = env.step(action)

        total_wait += waiting

        state = next_state

    env.close()

    ai_wait.append(total_wait)


# FIXED SIGNAL
for episode in range(episodes):

    env.start()

    total_wait = 0

    for step in range(50):

        next_state, reward, waiting = env.step(fixed=True)

        total_wait += waiting

    env.close()

    fixed_wait.append(total_wait)


print("\n===== COMPARISON =====")

print("AI Average Waiting:", np.mean(ai_wait))
print("Fixed Signal Waiting:", np.mean(fixed_wait))