import os
import sys
import traci

sumo_home = r"C:\Program Files (x86)\Eclipse\Sumo"

tools = os.path.join(sumo_home, "tools")
sys.path.append(tools)

sumo_binary = os.path.join(sumo_home, "bin", "sumo-gui.exe")

sumo_cmd = [sumo_binary, "-c", "intersection.sumocfg"]

traci.start(sumo_cmd)

step = 0

while step < 200:

    traci.simulationStep()

    vehicle_ids = traci.vehicle.getIDList()

    for vid in vehicle_ids:
        speed = traci.vehicle.getSpeed(vid)
        print("Vehicle:", vid, "Speed:", speed)

    print("------------------")

    step += 1

traci.close()