import random

scenarios = {
    "normal": 0.4,
    "rush_hour": 0.2,
    "night": 0.8
}

scenario = random.choice(list(scenarios.keys()))

print("Generated Scenario:", scenario)
print("Vehicle probability:", scenarios[scenario])