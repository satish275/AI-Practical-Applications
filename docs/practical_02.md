# Practical 02: Uninformed Search (BFS, DFS, and UCS)

## 1. Syllabus Objective
> Implement breadth-first search, depth-first search and uniform-cost search on graph or maze problems; compare search cost and path quality.

---

## 2. Learning Outcomes
- Master frontier data structures: FIFO Queue (BFS), LIFO Stack (DFS), Priority Queue (UCS).
- Analyze search space complexity in terms of branching factor b and depth d.
- Understand why BFS finds minimum hops while UCS guarantees minimum cumulative cost.
- Implement loop detection and visited sets to prevent infinite cycles.

---

## 3. Simple Explanation
When an AI needs to travel from city A to city G, it searches a network graph. BFS checks all cities 1 step away, then 2 steps away (broad search). DFS charges down one route as far as possible before backing up (deep search). UCS always expands whichever route currently has the lowest total travel cost (cost-conscious search).

---

## 4. Why Do We Need It?
Finding routes in delivery logistics, airline scheduling, and network packet routing requires systematic search algorithms that avoid getting lost in circular dead ends.

---

## 5. Real-Life Example
Intercity Road Routing: A truck driver needs to travel from City A to City G across tollways and highways. BFS finds the route with the fewest highway junctions, but it might take expensive toll roads. UCS finds the exact cheapest route by evaluating cumulative road tolls.

---

## 6. Where Do We Use It?
- GPS Navigation Systems & Traffic Routing
- Network Routing Protocols (OSPF using Dijkstra/UCS)
- Web Crawlers (BFS index traversal)
- Solving Mazes & Puzzle Solvers

---

## 7. Python Libraries
| Library | Type | Purpose |
|---|---|---|
| `collections.deque` | Built-in | High-performance O(1) FIFO Queue for BFS exploration. |
| `heapq` | Built-in | Min-heap Priority Queue for Uniform-Cost Search ordering by path cost g(n). |

---

## 8. Installation Commands
```bash
# Uses built-in collections and heapq modules
python --version
```

---

## 9. Step-by-Step Algorithm
1. Define graph representation with nodes and weighted directed edges.
2. Initialize frontier with start node: Queue for BFS, Stack for DFS, Priority Queue for UCS.
3. Maintain visited set and parent pointers for path reconstruction.
4. Pop node from frontier; if goal node is reached, reconstruct path and terminate.
5. For all unvisited neighbors, insert into frontier with updated path costs.
6. For UCS, if an already discovered node is reached with lower cost, update priority.
7. Record nodes expanded, path length, and total travel cost for comparative reporting.

---

## 10. Standalone Non-UI Python Program
File: `practical_02_search.py`
Path: `practicals/practical_02_search/non_ui.py`

### How to Run:
```bash
python practicals/practical_02_search/non_ui.py
```

---

## 11. Advantages & Limitations

### Advantages:
- BFS is complete and always finds the optimal path when all step costs are equal.
- DFS has very modest memory requirements O(b*d) compared to BFS O(b^d).
- UCS is complete and mathematically optimal for any graph with non-negative edge costs.
- No domain-specific heuristic knowledge is required.

### Limitations:
- BFS consumes exponential memory O(b^d) storing all nodes at current depth.
- DFS can get stuck in infinite depth loops or find extremely suboptimal paths.
- UCS can explore extensively in all directions if step costs are uniformly small.

---

## 12. Model Viva Questions & Answers
### Q1: What is the difference between BFS and DFS?
**Answer:** BFS explores nodes level-by-level using a FIFO queue, while DFS explores deeply along single branches using a LIFO stack before backtracking.

### Q2: Why does UCS guarantee an optimal path on weighted graphs?
**Answer:** Because UCS always expands the node with the lowest cumulative path cost g(n) first, ensuring no lower-cost alternative exists when the goal is popped.

### Q3: When is BFS preferred over UCS?
**Answer:** When all edges have equal cost (or unweighted), BFS is faster because simple FIFO queue operations are O(1) versus O(log N) heap operations in UCS.

### Q4: What is the space complexity of DFS versus BFS?
**Answer:** DFS space complexity is linear O(b*m) where m is maximum depth, whereas BFS space complexity is exponential O(b^d).

### Q5: What happens if a graph contains zero or negative cost edges in UCS?
**Answer:** UCS can fail or loop endlessly; Bellman-Ford algorithm must be used instead for negative edge weights.

