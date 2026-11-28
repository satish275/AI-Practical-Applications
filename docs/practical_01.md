# Practical 01: Simple Reflex and Goal-Based AI Agents

## 1. Syllabus Objective
> Set up Python environment for AI and implement a simple reflex or goal-based agent in a toy environment.

---

## 2. Learning Outcomes
- Understand the fundamental architecture of intelligent agents (Sensors, Actuators, Environment, Agent Function).
- Differentiate between condition-action reflex behavior and goal-directed decision making.
- Formulate states, percepts, actions, and performance measures in a simulated environment.
- Evaluate when reflex agents fail due to lack of memory and when goal-based agents are required.

---

## 3. Simple Explanation
An AI agent is an entity that perceives its surrounding world through sensors and takes actions using actuators. A reflex agent acts immediately on the current sensor reading (IF condition THEN action), like an automatic thermostat. A goal-based agent has an explicit target in mind and plans actions that bring the current state closer to that target.

---

## 4. Why Do We Need It?
Without agent modeling, software can only execute rigid pre-programmed scripts. Agent theory enables systems to respond dynamically to changing conditions and purposefully achieve desired states in unpredictable environments.

---

## 5. Real-Life Example
Smart HVAC & Air Purification System: A smart hotel room monitors temperature and airborne dust. If temperature rises above 26°C, a reflex agent immediately switches on the AC. A goal-based agent, however, knows the occupant wants 22°C by 6:00 PM and progressively moderates heating/cooling cycles to achieve this target with minimal energy consumption.

---

## 6. Where Do We Use It?
- Thermostats & Smart Home Climate Control (Google Nest, Ecobee)
- Autonomous Robotic Vacuum Cleaners (iRobot Roomba)
- Automated Stock Market Arbitrage Bots
- Industrial Factory Process Temperature Controllers

---

## 7. Python Libraries
| Library | Type | Purpose |
|---|---|---|
| `Standard Python` | Built-in | Object-oriented class structures, state evaluation, and sensor-actuator loops. |

---

## 8. Installation Commands
```bash
# Standard Python built-in, no external dependencies required for core logic
python --version
```

---

## 9. Step-by-Step Algorithm
1. Initialize the environment with initial temperature, cleanliness state, and actuators.
2. Read percept from simulated sensors (Current Temperature, Dust Detected).
3. If Agent Type is Reflex: Evaluate condition-action rules on current percept.
4. If Agent Type is Goal-Based: Compute difference between Current State and Goal State, choosing the action that reduces this gap.
5. Actuate environment (Apply action: Heat, Cool, Clean, Standby).
6. Check if target goal is satisfied; if so, transition to standby mode.
7. Log state transitions and repeat for subsequent time steps.

---

## 10. Standalone Non-UI Python Program
File: `practical_01_agent.py`
Path: `practicals/practical_01_agent/non_ui.py`

### How to Run:
```bash
python practicals/practical_01_agent/non_ui.py
```

---

## 11. Advantages & Limitations

### Advantages:
- Extremely low computational overhead and near-instant response time for reflex agents.
- Goal-based agents are flexible and easily adapt when the target goal changes without rewriting rules.
- Clear separation of concerns between environment state and agent decision logic.
- Modular architecture simplifies adding new sensors and actuators.

### Limitations:
- Reflex agents suffer from infinite loops in partially observable environments.
- Reflex agents cannot plan sequences of actions or handle delayed rewards.
- Goal-based agents require state-transition models and search overhead to plan multi-step paths.

---

## 12. Model Viva Questions & Answers
### Q1: What is an AI Agent and what is the PEAS framework?
**Answer:** An agent perceives its environment and acts rationally. PEAS stands for Performance measure, Environment, Actuators, and Sensors.

### Q2: What is the key limitation of a simple reflex agent?
**Answer:** It operates strictly on the current percept and lacks memory, causing failure or infinite loops when the environment is partially observable.

### Q3: How does a goal-based agent differ from a reflex agent?
**Answer:** A goal-based agent evaluates actions against an explicit desirable future goal state rather than relying solely on immediate condition-action rules.

### Q4: What is a rational agent?
**Answer:** A rational agent is one that selects an action expected to maximize its performance measure based on its percept sequence and built-in knowledge.

### Q5: Give two real-world examples of goal-based agents.
**Answer:** GPS navigation routing (finding path to destination) and autonomous delivery drones (navigating to delivery drop points).

