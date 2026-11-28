"""Practical 3: A* hospital delivery robot; compare three heuristics."""
import heapq
import math

GRAPH = {
    "Pharmacy": {"Reception": 2, "Ward_A": 4},
    "Reception": {"Pharmacy": 2, "Ward_B": 3, "Emergency": 5},
    "Ward_A": {"Pharmacy": 4, "Ward_B": 2, "ICU": 7},
    "Ward_B": {"Reception": 3, "Ward_A": 2, "Ward_C": 3},
    "Emergency": {"Reception": 5, "Ward_C": 2},
    "Ward_C": {"Ward_B": 3, "Emergency": 2, "ICU": 3},
    "ICU": {"Ward_A": 7, "Ward_C": 3},
}
XY = {"Pharmacy": (0, 0), "Reception": (1, 1), "Ward_A": (1, -1),
      "Ward_B": (2, 0), "Emergency": (2, 2), "Ward_C": (3, 1), "ICU": (4, 0)}


def heuristic(node, goal, kind):
    x1, y1 = XY[node]
    x2, y2 = XY[goal]
    if kind == "manhattan":
        return abs(x1 - x2) + abs(y1 - y2)
    if kind == "euclidean":
        return math.hypot(x1 - x2, y1 - y2)
    return 0


def a_star(start, goal, kind):
    heap = [(heuristic(start, goal, kind), 0, start, [start])]
    best = {start: 0}
    expanded = 0
    while heap:
        _, cost, node, path = heapq.heappop(heap)
        if cost != best.get(node):
            continue
        expanded += 1
        if node == goal:
            return path, cost, expanded
        for nxt, step in GRAPH[node].items():
            new_cost = cost + step
            if new_cost < best.get(nxt, math.inf):
                best[nxt] = new_cost
                priority = new_cost + heuristic(nxt, goal, kind)
                heapq.heappush(heap, (priority, new_cost, nxt, path + [nxt]))
    return [], None, expanded


def main():
    start, goal = "Pharmacy", "ICU"
    print(f"Medicine delivery: {start} -> {goal}")
    for kind in ("zero", "manhattan", "euclidean"):
        path, cost, expanded = a_star(start, goal, kind)
        print(f"{kind:10} {' -> '.join(path)} | cost={cost} | expanded={expanded}")
    print("All three heuristics return an optimal route for this map.")


if __name__ == "__main__":
    main()
