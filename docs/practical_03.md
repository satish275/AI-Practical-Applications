# Practical 03: A* Heuristic Search and Path Planning

## 1. Syllabus Objective
> Implement A* or heuristic search for 8-puzzle/path planning and evaluate the effect of different heuristics.

---

## 2. Learning Outcomes
- Understand the evaluation function f(n) = g(n) + h(n).
- Differentiate between admissible heuristics (h(n) <= h*(n)) and consistent heuristics.
- Implement Open Set (priority queue) and Closed Set (visited tracker).
- Compare search efficiency: Manhattan Distance vs Euclidean Distance vs Zero Heuristic.

---

## 3. Simple Explanation
A* is an intelligent search algorithm that combines the actual distance already traveled (g) with an educated guess of remaining distance to the goal (h). By prioritizing nodes with the lowest f = g + h, A* heads straight toward the target instead of searching aimlessly in all directions.

---

## 4. Why Do We Need It?
Uninformed search algorithms like BFS waste time expanding nodes away from the goal. In large maps (e.g. video game worlds or warehouse floors), A* cuts search time by over 90% using heuristic guidance.

---

## 5. Real-Life Example
Warehouse Autonomous Mobile Robot (AMR): An automated forklift in an Amazon fulfillment center must navigate between storage shelves to a packing station. Using Manhattan distance on a grid, A* calculates the optimal collision-free route in milliseconds.

---

## 6. Where Do We Use It?
- Video Game Pathfinding (NPCs, RTS games, StarCraft)
- Automated Guided Vehicles (AGVs) in Smart Warehouses
- Google Maps Pedestrian and Driving Navigation
- Robotic Arm Trajectory Planning

---

## 7. Python Libraries
| Library | Type | Purpose |
|---|---|---|
| `heapq` | Built-in | Min-heap for Open Set priority queue ordered by f(n) = g(n) + h(n). |
| `math` | Built-in | Square root and Euclidean distance calculations. |

---

## 8. Installation Commands
```bash
# Standard Python math and heapq built-in
python --version
```

---

## 9. Step-by-Step Algorithm
1. Initialize Open Set with start node having g = 0 and f = h(start).
2. Initialize Closed Set to keep track of fully explored grid cells.
3. Pop node n with minimum f(n) from Open Set.
4. If n is the Goal, reconstruct optimal path by tracing parents backward and return.
5. Move n to Closed Set.
6. For each allowable neighbor (Up, Down, Left, Right): If obstacle or in Closed Set, skip.
7. Compute tentative g = g(n) + 1. If lower than recorded g(neighbor), update parent, g, f, and add to Open Set.
8. Repeat until Goal is reached or Open Set becomes empty.

---

## 10. Standalone Non-UI Python Program
File: `practical_03_astar.py`
Path: `practicals/practical_03_astar/non_ui.py`

### How to Run:
```bash
python practicals/practical_03_astar/non_ui.py
```

---

## 11. Advantages & Limitations

### Advantages:
- Guaranteed optimal path if the heuristic is admissible (never overestimates).
- Significantly fewer nodes explored compared to Dijkstra or BFS.
- Flexibility to balance speed and accuracy by tuning the heuristic function.
- Optimally efficient: No other optimal algorithm expands fewer nodes for a given heuristic.

### Limitations:
- High memory consumption: Keeps all open nodes in memory (O(b^d)).
- Performance degrades if the heuristic is poorly informed or overestimating.
- Can be slow on massive maps without hierarchical or jump-point optimizations.

---

## 12. Model Viva Questions & Answers
### Q1: What is the formula for the A* evaluation function?
**Answer:** f(n) = g(n) + h(n), where g(n) is the cost from start to node n, and h(n) is the estimated cost from n to goal.

### Q2: What makes a heuristic 'admissible'?
**Answer:** A heuristic is admissible if it never overestimates the true cost to reach the goal (i.e., h(n) <= h*(n) for all n).

### Q3: What happens if h(n) = 0 for all nodes in A*?
**Answer:** The algorithm reduces exactly to Dijkstra's Algorithm (Uniform-Cost Search).

### Q4: Why is Manhattan distance better than Euclidean distance for 4-way grid navigation?
**Answer:** Because diagonal motion is disallowed; Manhattan distance reflects the true minimum number of steps required, making it tighter and more informative.

### Q5: What is the Open Set and Closed Set in A*?
**Answer:** Open Set stores discovered nodes waiting to be evaluated; Closed Set stores nodes that have already been expanded.

