"""
Practical 1: Simple Reflex and Goal-Based Agent
Animated cleaning robot -- Sense -> Think -> Act -> Clean cycle.
"""


class SmartRoomEnvironment:
    """Hotel / home room with temperature and dirt sensors."""

    def __init__(self, temperature=28.0, is_dirty=True, target_temp=22.0):
        self.temperature = float(temperature)
        self.is_dirty = bool(is_dirty)
        self.target_temp = float(target_temp)
        self.ac_on = False
        self.heater_on = False
        self.cleaner_on = False
        self.dust_level = 100 if is_dirty else 0
        self.robot_x = 12
        self.robot_phase = "idle"

    def get_percept(self):
        return {
            "temperature": round(self.temperature, 1),
            "is_dirty": self.is_dirty,
            "dust_level": self.dust_level,
            "ac_on": self.ac_on,
            "heater_on": self.heater_on,
            "cleaner_on": self.cleaner_on,
            "robot_x": self.robot_x,
            "robot_phase": self.robot_phase,
        }

    def apply_action(self, action):
        if action == "TURN_ON_AC":
            self.ac_on = True
            self.heater_on = False
            self.temperature = max(16.0, self.temperature - 2.0)
            self.robot_phase = "cooling"
        elif action == "TURN_ON_HEATER":
            self.heater_on = True
            self.ac_on = False
            self.temperature = min(35.0, self.temperature + 2.0)
            self.robot_phase = "heating"
        elif action == "TURN_ON_CLEANER":
            self.cleaner_on = True
            self.dust_level = max(0, self.dust_level - 55)
            self.is_dirty = self.dust_level > 0
            self.robot_x = min(88, self.robot_x + 28)
            self.robot_phase = "cleaning"
        elif action == "TURN_OFF_CLIMATE":
            self.ac_on = False
            self.heater_on = False
            self.robot_phase = "standby"
        elif action == "TURN_OFF_CLEANER":
            self.cleaner_on = False
            self.robot_phase = "done" if not self.is_dirty else "idle"
        elif action == "MAINTAIN_STANDBY":
            self.ac_on = False
            self.heater_on = False
            self.cleaner_on = False
            self.robot_phase = "done" if (not self.is_dirty and abs(self.temperature - self.target_temp) <= 0.5) else "idle"
        elif action == "THINK":
            self.robot_phase = "thinking"


class SimpleReflexAgent:
    def __init__(self, temp_upper=26.0, temp_lower=19.0):
        self.temp_upper = temp_upper
        self.temp_lower = temp_lower

    def decide_action(self, percept):
        temp = percept["temperature"]
        is_dirty = percept["is_dirty"]

        if is_dirty and not percept["cleaner_on"]:
            return (
                "TURN_ON_CLEANER",
                "Dust detected -> Vacuum ON",
                "I sense dirt. Reflex rule: IF dirty THEN clean.",
            )
        if temp > self.temp_upper and not percept["ac_on"]:
            return (
                "TURN_ON_AC",
                f"Temp {temp} deg C > {self.temp_upper} deg C -> AC ON",
                "Too warm. Reflex rule: IF hot THEN cool.",
            )
        if temp < self.temp_lower and not percept["heater_on"]:
            return (
                "TURN_ON_HEATER",
                f"Temp {temp} deg C < {self.temp_lower} deg C -> Heater ON",
                "Too cold. Reflex rule: IF cold THEN heat.",
            )
        if self.temp_lower <= temp <= self.temp_upper and (percept["ac_on"] or percept["heater_on"]):
            return (
                "TURN_OFF_CLIMATE",
                "Comfortable range -> Climate OFF",
                "Temperature OK. Power down climate.",
            )
        if not is_dirty and percept["cleaner_on"]:
            return (
                "TURN_OFF_CLEANER",
                "Floor clean -> Vacuum OFF",
                "Cleaning complete. Stop vacuum.",
            )
        return (
            "MAINTAIN_STANDBY",
            "Sensors normal -> Standby",
            "Everything looks fine. Standing by.",
        )


class GoalBasedAgent:
    def __init__(self, target_temp=22.0, target_clean=True):
        self.target_temp = target_temp
        self.target_clean = target_clean

    def evaluate_goal_status(self, percept):
        temp_ok = abs(percept["temperature"] - self.target_temp) <= 0.5
        clean_ok = percept["is_dirty"] is False
        return temp_ok and clean_ok

    def decide_action(self, percept):
        temp = percept["temperature"]
        is_dirty = percept["is_dirty"]
        delta = temp - self.target_temp

        if is_dirty and self.target_clean:
            return (
                "TURN_ON_CLEANER",
                "Goal: clean room -> Vacuum ON",
                f"Thinking... Goal needs clean floor. Dust={percept.get('dust_level', '?')}%. Cleaning path.",
            )
        if delta > 0.5:
            return (
                "TURN_ON_AC",
                f"Goal {self.target_temp} deg C (now {temp} deg C) -> Cool",
                f"Thinking... ΔT = +{delta:.1f} deg C. Cooling toward goal.",
            )
        if delta < -0.5:
            return (
                "TURN_ON_HEATER",
                f"Goal {self.target_temp} deg C (now {temp} deg C) -> Heat",
                f"Thinking... ΔT = {delta:.1f} deg C. Heating toward goal.",
            )
        return (
            "MAINTAIN_STANDBY",
            "Goal reached -> Standby",
            f"Goal satisfied! Temp={temp} deg C, Clean={not is_dirty}. Mission complete.",
        )


def run_agent_simulation(
    agent_type="reflex",
    initial_temp=29.0,
    initial_dirty=True,
    target_temp=22.0,
    max_steps=8,
):
    """
    Multi-step Sense -> Think -> Act simulation for animated robot UI.
    """
    env = SmartRoomEnvironment(
        temperature=initial_temp,
        is_dirty=initial_dirty,
        target_temp=target_temp,
    )
    if agent_type == "goal":
        agent = GoalBasedAgent(target_temp=target_temp, target_clean=True)
    else:
        agent = SimpleReflexAgent(temp_upper=26.0, temp_lower=19.0)

    steps_log = []
    animation_frames = []

    for step in range(1, max_steps + 1):
        percept = env.get_percept()

        # Frame 1: Sense
        animation_frames.append({
            "step": step,
            "phase": "sense",
            "label": "SENSE",
            "thought": f"Sensors: Temp={percept['temperature']} deg C, Dust={percept['dust_level']}%, Dirty={percept['is_dirty']}",
            "temperature": percept["temperature"],
            "dust_level": percept["dust_level"],
            "is_dirty": percept["is_dirty"],
            "robot_x": percept["robot_x"],
            "robot_phase": "sensing",
            "ac_on": percept["ac_on"],
            "heater_on": percept["heater_on"],
            "cleaner_on": percept["cleaner_on"],
        })

        action, reason, thought = agent.decide_action(percept)

        # Frame 2: Think
        animation_frames.append({
            "step": step,
            "phase": "think",
            "label": "THINK",
            "thought": thought,
            "action": action,
            "temperature": percept["temperature"],
            "dust_level": percept["dust_level"],
            "is_dirty": percept["is_dirty"],
            "robot_x": percept["robot_x"],
            "robot_phase": "thinking",
            "ac_on": percept["ac_on"],
            "heater_on": percept["heater_on"],
            "cleaner_on": percept["cleaner_on"],
        })

        goal_reached = False
        if isinstance(agent, GoalBasedAgent):
            goal_reached = agent.evaluate_goal_status(percept)
        else:
            goal_reached = (19.0 <= percept["temperature"] <= 26.0) and (not percept["is_dirty"])

        steps_log.append({
            "step": step,
            "temperature": percept["temperature"],
            "is_dirty": percept["is_dirty"],
            "dust_level": percept["dust_level"],
            "action": action,
            "reason": reason,
            "thought": thought,
            "ac_on": percept["ac_on"],
            "heater_on": percept["heater_on"],
            "cleaner_on": percept["cleaner_on"],
            "goal_reached": goal_reached,
            "robot_x": percept["robot_x"],
            "robot_phase": "thinking",
        })

        env.apply_action(action)
        after = env.get_percept()

        # Frame 3: Act / Clean
        animation_frames.append({
            "step": step,
            "phase": "act",
            "label": "ACT / CLEAN",
            "thought": reason,
            "action": action,
            "temperature": after["temperature"],
            "dust_level": after["dust_level"],
            "is_dirty": after["is_dirty"],
            "robot_x": after["robot_x"],
            "robot_phase": after["robot_phase"],
            "ac_on": after["ac_on"],
            "heater_on": after["heater_on"],
            "cleaner_on": after["cleaner_on"],
            "goal_reached": goal_reached,
        })

        if goal_reached and step >= 2:
            break

    final = env.get_percept()
    return {
        "agent_type": agent_type,
        "scenario": "Animated Cleaning Robot -- Hotel Smart Room",
        "initial_state": {
            "temperature": initial_temp,
            "is_dirty": initial_dirty,
            "target_temp": target_temp,
            "dust_level": 100 if initial_dirty else 0,
        },
        "final_state": final,
        "total_steps": len(steps_log),
        "steps": steps_log,
        "animation_frames": animation_frames,
        "process": ["Sense", "Think", "Act", "Clean"],
    }
