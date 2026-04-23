import sys
import os
import random
import subprocess
import re

sim_path = os.path.abspath("../simulation/intersection_rl")

# Traffic density scenarios
scenarios = {
    "night_traffic": 0.8,
    "normal_traffic": 0.4,
    "rush_hour": 0.2
}

scenario = random.choice(list(scenarios.keys()))
probability = scenarios[scenario]

print("Generated Scenario:", scenario)
print("Vehicle generation probability:", probability)

# Step 1: Generate routes
cmd = f'python "%SUMO_HOME%\\tools\\randomTrips.py" -n intersection.net.xml -r routes.rou.xml -e 150 -p {probability} --validate --seed 42'  #previously everytime i run i get new route, but now i changed it to seed 42.
subprocess.run(cmd, shell=True, cwd=sim_path)

# Step 2: Randomize vehicle types
route_file = os.path.join(sim_path, "routes.rou.xml")

with open(route_file, "r") as f:
    data = f.read()

vehicle_types = ["car", "bike", "bus", "truck", "auto"]

data = re.sub(
    r'<vehicle',
    lambda m: f'<vehicle type="{random.choice(vehicle_types)}"',
    data
)

with open(route_file, "w") as f:
    f.write(data)

print("Vehicle types randomized.")

# Step 3: Start SUMO
subprocess.run("sumo-gui intersection.sumocfg", shell=True, cwd=sim_path)