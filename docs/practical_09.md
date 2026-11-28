# Practical 09: STRIPS and Goal-Stack Automated Planning

## 1. Syllabus Objective
> Implement a simple planning problem using STRIPS / goal-stack planning for Blocks World, logistics, or robot navigation.

---

## 2. Learning Outcomes
- Formalize planning domains using STRIPS representation (Preconditions, Add Effects, Delete Effects).
- Differentiate between state-space search and goal-stack planning.
- Generate linear action plans to transition from Initial State to Goal State.
- Understand and resolve goal interactions (e.g., the Sussman Anomaly in Blocks World).

---

## 3. Simple Explanation
Planning is about deciding what actions to take to reach a goal. In STRIPS planning, every action has rules: what must be true before doing it (Preconditions), what becomes true after (Add list), and what stops being true (Delete list). The AI searches through actions to find a sequence that moves the world from the starting state to the goal.

---

## 4. Why Do We Need It?
Robots and autonomous systems cannot simply follow fixed routes; they must sequence physical actions (move, pick, place, charge) dynamically based on changing orders and obstacles.

---

## 5. Real-Life Example
Warehouse Logistics Robot Dispatch: A warehouse robot at Storage needs to deliver Package A to Dock 1 and Package B to Dock 2, then park at the Charging Bay. The STRIPS planner automatically generates the optimal 8-step sequence: Pick P1 -> Move -> Drop P1 -> Return -> Pick P2 -> Move -> Drop P2 -> Move to Charger.

---

## 6. Where Do We Use It?
- Automated Guided Vehicles (AGVs) in Smart Warehouses
- NASA Mars Rover Activity Planning & Scheduling
- Industrial Assembly Line Robotic Arm Sequencing
- Autonomous Deep-Sea & Space Exploration Probes

---

## 7. Python Libraries
| Library | Type | Purpose |
|---|---|---|
| `Standard Python` | Built-in | Set operations, state transition tracking, and breadth-first forward state-space search. |

---

## 8. Installation Commands
```bash
# Standard Python built-in, no external libraries required
python --version
```

---

## 9. Step-by-Step Algorithm
1. Define State Space using first-order predicates: At(Robot, Loc), Holding(Pkg), GripperEmpty.
2. Define STRIPS Action Schemas: MOVE(l1, l2), PICK(pkg, loc), DROP(pkg, loc).
3. Specify Initial State predicates and Goal State predicates.
4. Initialize search queue with Initial State and empty plan.
5. Pop state; check if all Goal State predicates are satisfied.
6. For each action: If Preconditions are a subset of Current State, generate Next State = (Current - Delete) + Add.
7. If Next State has not been visited, enqueue with extended plan.
8. Output the sequence of actions and state transitions upon reaching the goal.

---

## 10. Standalone Non-UI Python Program
File: `practical_09_planning.py`
Path: `practicals/practical_09_planning/non_ui.py`

### How to Run:
```bash
python practicals/practical_09_planning/non_ui.py
```

---

## 11. Advantages & Limitations

### Advantages:
- Decouples domain physics (action schemas) from problem instances (initial and goal states).
- Guaranteed valid plans: Every step satisfies physical preconditions.
- Reusable across varied domains: Works equally well for warehouse logistics, Blocks World, or robot navigation.
- Provides clear, interpretable action sequences.

### Limitations:
- Suffers from combinatorial state explosion in large domains with many objects.
- Classical STRIPS assumes deterministic, instantaneous actions and fully observable worlds.
- Does not natively model continuous time, resource consumption, or concurrent actions.

---

## 12. Model Viva Questions & Answers
### Q1: What does STRIPS stand for and what are its components?
**Answer:** Stanford Research Institute Problem Solver. An action consists of: Action Name, Preconditions, Add Effects, and Delete Effects.

### Q2: What is the Sussman Anomaly in AI planning?
**Answer:** A classic Blocks World problem where achieving one subgoal first undoes the other subgoal, proving that simple non-interleaved goal stacks fail.

### Q3: What is the difference between progression and regression planning?
**Answer:** Progression searches forward from initial state to goal; regression searches backward from goal state to initial state.

### Q4: Why is the Delete list necessary in STRIPS?
**Answer:** To remove facts that are no longer true after an action is executed (e.g., picking an object deletes 'At(Object, Location)').

### Q5: What is PDDL?
**Answer:** Planning Domain Definition Language; the standard formal language used to encode planning domains and problems for modern AI planners.

