import os
import sys
import traci
import numpy as np

# SUMO path
SUMO_HOME = r"C:\Program Files (x86)\Eclipse\Sumo"
tools = os.path.join(SUMO_HOME, "tools")
sys.path.append(tools)

sumo_binary = os.path.join(SUMO_HOME, "bin", "sumo.exe")  # pehle tha sumo-gui.exe, ab sumo.exe kar diya hai....10x faster


class TrafficEnv:

    def __init__(self):
        self.tls_id = "B1"

        self.sumo_cmd = [
            sumo_binary,
            "-c",
            "../simulation/intersection_rl/intersection.sumocfg"
        ]

    def start(self):
        traci.start(self.sumo_cmd)

    def close(self):
        traci.close()

    def get_state(self):

        lanes = traci.trafficlight.getControlledLanes(self.tls_id)

        north = 0
        south = 0
        east = 0
        west = 0

        for lane in lanes:

            edge = lane.split("_")[0]
            count = traci.lane.getLastStepVehicleNumber(lane)

            if edge.startswith("B2B1"):
                north += count

            elif edge.startswith("B0B1"):
                south += count

            elif edge.startswith("C1B1"):
                east += count

            elif edge.startswith("A1B1"):
                west += count

        return np.array([north, south, east, west])

    def compute_reward(self):

        lanes = traci.trafficlight.getControlledLanes(self.tls_id)

        waiting_time = 0

        for lane in lanes:
            waiting_time += traci.lane.getWaitingTime(lane)

        return -waiting_time

    def step(self, action=None, fixed=False):

        if not fixed:
            traci.trafficlight.setPhase(self.tls_id, action)

        for _ in range(10):
            traci.simulationStep()

        waiting_time = sum(traci.lane.getLastStepHaltingNumber(lane)
                for lane in traci.lane.getIDList())

        reward = -waiting_time

        next_state = self.get_state()

        return next_state, reward, waiting_time