import os
import sys
import traci

sumo_home = r"C:\Program Files (x86)\Eclipse\Sumo"

tools = os.path.join(sumo_home, "tools")
sys.path.append(tools)

sumo_binary = os.path.join(sumo_home, "bin", "sumo-gui.exe")

sumo_cmd = [sumo_binary, "-c", "intersection.sumocfg"]

traci.start(sumo_cmd)

tls_id = "B1"

print("Phases for traffic light:", tls_id)

logic = traci.trafficlight.getAllProgramLogics(tls_id)

for phase in logic[0].phases:
    print(phase.state)

traci.close()