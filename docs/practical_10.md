# Practical 10: Markov Decision Processes & Value Iteration

## 1. Syllabus Objective
> Implement value iteration or policy-based decision making in a grid-world or similar sequential decision-making environment.

---

## 2. Learning Outcomes
- Model sequential decision making as a Markov Decision Process (S, A, P, R, gamma).
- Apply the Bellman Optimality Equation iteratively to compute state values V(s).
- Extract the optimal directional policy pi*(s) from converged utility values.
- Analyze how discount factor gamma and living rewards change agent risk appetite.

---

## 3. Simple Explanation
Reinforcement learning agents operate in environments where their actions have uncertain outcomes. Value Iteration calculates how valuable every position in a grid world is. A cell near a +1.0 Goal has high value, while cells near a -1.0 Pit have negative value. By repeatedly updating values using the Bellman equation, the agent learns the best direction (policy) to move from every square.

---

## 4. Why Do We Need It?
In dynamic worlds where actions can slip (e.g. 80% go straight, 10% veer left, 10% veer right), deterministic pathfinding fails. MDPs find policies that are robust to probabilistic errors.

---

## 5. Real-Life Example
Autonomous Rover Navigation on Rough Terrain: A Mars rover navigating a rocky grid aims for a science objective (+1.0) while avoiding a cliff edge (-1.0). When moving close to the cliff, the optimal policy steers away from the edge to ensure that even if wheels slip, it never falls in.

---

## 6. Where Do We Use It?
- Autonomous Vehicle Trajectory Planning & Braking
- Automated Algorithmic Trading & Portfolio Rebalancing
- HVAC Energy Optimization Policies in Large Facilities
- Robotic Manipulation in Slippery Environments

---

## 7. Python Libraries
| Library | Type | Purpose |
|---|---|---|
| `Standard Python` | Built-in | State-value mapping, dynamic programming updates, and policy extraction. |
| `numpy (optional)` | External | Array operations for grid value matrices. |

---

## 8. Installation Commands
```bash
# Built-in Python handles core logic; optional numpy
pip install numpy
```

---

## 9. Step-by-Step Algorithm
1. Define Grid World: 3 Rows x 4 Columns, Wall at (1, 1), Goal at (0, 3) (+1.0), Pit at (1, 3) (-1.0).
2. Set MDP Parameters: Discount factor gamma = 0.9, living step reward = -0.04, slip probability = 0.2.
3. Initialize all state values V_0(s) = 0 for non-terminals.
4. For iteration k = 1, 2, ...:
5. For each state s: Compute Q(s, a) = sum_{s'} P(s'|s,a) [ R(s,a,s') + gamma * V_k(s') ] for all actions.
6. Set V_{k+1}(s) = max_a Q(s, a).
7. Track maximum change delta = max |V_{k+1}(s) - V_k(s)|.
8. If delta < threshold (convergence), terminate.
9. Extract optimal policy: pi*(s) = argmax_a Q(s, a).

---

## 10. Standalone Non-UI Python Program
File: `practical_10_value_iteration.py`
Path: `practicals/practical_10_value_iteration/non_ui.py`

### How to Run:
```bash
python practicals/practical_10_value_iteration/non_ui.py
```

---

## 11. Advantages & Limitations

### Advantages:
- Guaranteed convergence to the unique optimal value function V*(s).
- Handles stochastic action outcomes (slipping, friction) naturally.
- Produces a complete policy: Tells the agent what to do from every possible state.
- Mathematically grounded in dynamic programming and Markov theory.

### Limitations:
- Curse of dimensionality: State space grows exponentially with problem dimensions.
- Requires full knowledge of the environment transition probabilities P(s'|s, a) and reward model R.
- Can be slow to converge when discount factor gamma is very close to 1.0.

---

## 12. Model Viva Questions & Answers
### Q1: What is the Markov Property in an MDP?
**Answer:** The future state depends only on the current state and action, not on the sequence of prior states (memoryless property).

### Q2: Write the Bellman Optimality Equation for state values.
**Answer:** V*(s) = max_a sum_{s'} P(s'|s, a) [ R(s, a, s') + gamma * V*(s') ].

### Q3: What is the role of the discount factor gamma?
**Answer:** It values immediate rewards over distant future rewards and ensures mathematical convergence of infinite horizon sums (0 <= gamma < 1).

### Q4: What is a 'living reward' and how does it influence behavior?
**Answer:** A reward received for every step taken. Highly negative living rewards encourage the agent to end the game quickly; positive rewards encourage staying alive indefinitely.

### Q5: What is the difference between Value Iteration and Q-Learning?
**Answer:** Value Iteration is model-based (requires knowing transition probabilities P and rewards R); Q-Learning is model-free reinforcement learning learned from trial and error.

