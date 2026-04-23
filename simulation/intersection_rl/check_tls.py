import os
import sys
import traci

# SUMO installation path
sumo_home = r"C:\Program Files (x86)\Eclipse\Sumo"

tools = os.path.join(sumo_home, "tools")
sys.path.append(tools)

# SUMO GUI executable
sumo_binary = os.path.join(sumo_home, "bin", "sumo-gui.exe")

sumo_cmd = [sumo_binary, "-c", "intersection.sumocfg"]

traci.start(sumo_cmd)

print("Traffic Light IDs:")
print(traci.trafficlight.getIDList())

traci.close()