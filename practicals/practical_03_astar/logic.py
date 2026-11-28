"""
Practical 3: A* Heuristic Search -- AI Hospital / Emergency Path Planner
Evaluates Zero, Manhattan, and Euclidean heuristics on a real hospital map.
"""

import heapq
import math
import time

# ---------------------------------------------------------------------------
# Real-life hospital graph (edge weight = corridor travel cost / time units)
# ---------------------------------------------------------------------------
HOSPITAL_GRAPH = {
    "Pharmacy": [("Reception", 2), ("Ward B", 4)],
    "Reception": [("Pharmacy", 2), ("Laboratory", 2), ("Emergency", 4)],
    "Ward B": [("Pharmacy", 4), ("Emergency", 3), ("ICU", 3)],
    "Laboratory": [("Reception", 2), ("Ward A", 3)],
    "Emergency": [("Reception", 4), ("Ward B", 3), ("Ward A", 2)],
    "Ward A": [("Laboratory", 3), ("Emergency", 2)],
    "ICU": [("Ward B", 3)],
}

# Coordinates for heuristic estimates (x, y)
COORDINATES = {
    "Pharmacy": (0, 0),
    "Reception": (2, 0),
    "Ward B": (4, 0),
    "ICU": (5, 2),
    "Laboratory": (2, -2),
    "Emergency": (4, -2),
    "Ward A": (5, -4),
}

# SVG layout positions for the UI map
HOSPITAL_POSITIONS = {
    "ICU": {"x": 380, "y": 55},
    "Pharmacy": {"x": 160, "y": 150},
    "Ward B": {"x": 520, "y": 150},
    "Reception": {"x": 160, "y": 250},
    "Emergency": {"x": 520, "y": 250},
    "Laboratory": {"x": 160, "y": 350},
    "Ward A": {"x": 520, "y": 350},
}

HOSPITAL_LOCATIONS = list(HOSPITAL_GRAPH.keys())

# Legacy grid defaults (kept for older non-UI / tests that expect grid fields)
DEFAULT_GRID_SIZE = 8
DEFAULT_START = [0, 0]
DEFAULT_GOAL = [7, 7]
DEFAULT_OBSTACLES = [
    [1, 3], [2, 3], [3, 3], [4, 3],
    [4, 4], [4, 5],
    [2, 6], [2, 7], [6, 1], [6, 2], [6, 3],
]


def heuristic_manhattan(p1, p2):
    """Manhattan Distance: |x1 - x2| + |y1 - y2|"""
    return abs(p1[0] - p2[0]) + abs(p1[1] - p2[1])


def heuristic_euclidean(p1, p2):
    """Euclidean Distance: sqrt((x1 - x2)^2 + (y1 - y2)^2)"""
    return math.sqrt((p1[0] - p2[0]) ** 2 + (p1[1] - p2[1]) ** 2)


def heuristic_zero(p1, p2):
    """Zero Heuristic -- A* behaves like Uniform-Cost Search."""
    return 0


def _h_value(node, goal, heuristic_type):
    c1 = COORDINATES[node]
    c2 = COORDINATES[goal]
    if heuristic_type == "euclidean":
        return round(heuristic_euclidean(c1, c2), 3)
    if heuristic_type == "zero":
        return 0.0
    return float(heuristic_manhattan(c1, c2))


def _heuristic_label(heuristic_type):
    return {
        "manhattan": "Manhattan Distance",
        "euclidean": "Euclidean Distance",
        "zero": "Zero Heuristic (UCS-like)",
    }.get(heuristic_type, heuristic_type)


def a_star_hospital(start="Pharmacy", goal="Emergency", heuristic_type="manhattan"):
    """
    Graph A* on the hospital map.
    f(n) = g(n) + h(n)
    """
    if start not in HOSPITAL_GRAPH or goal not in HOSPITAL_GRAPH:
        raise ValueError(f"Unknown location. Valid: {', '.join(HOSPITAL_LOCATIONS)}")

    start_time = time.perf_counter()
    counter = 0
    open_heap = []
    g_score = {start: 0.0}
    h0 = _h_value(start, goal, heuristic_type)
    f0 = g_score[start] + h0
    heapq.heappush(open_heap, (f0, counter, start))
    parent = {start: None}
    open_set = {start}
    closed = set()
    step_history = []
    path_found = False
    step_num = 0

    while open_heap:
        current_f, _, current = heapq.heappop(open_heap)
        if current not in open_set:
            continue
        open_set.remove(current)
        closed.add(current)
        step_num += 1

        g = g_score[current]
        h = _h_value(current, goal, heuristic_type)
        step_history.append({
            "step": step_num,
            "current_node": current,
            "g": round(g, 3),
            "h": round(h, 3),
            "f": round(g + h, 3),
            "open": sorted(list(open_set)),
            "closed": sorted(list(closed)),
        })

        if current == goal:
            path_found = True
            break

        for neighbor, weight in sorted(HOSPITAL_GRAPH.get(current, []), key=lambda x: x[0]):
            if neighbor in closed:
                continue
            tentative_g = g + weight
            if neighbor not in g_score or tentative_g < g_score[neighbor]:
                parent[neighbor] = current
                g_score[neighbor] = tentative_g
                h_val = _h_value(neighbor, goal, heuristic_type)
                f_val = tentative_g + h_val
                counter += 1
                heapq.heappush(open_heap, (f_val, counter, neighbor))
                open_set.add(neighbor)

    path = []
    if path_found:
        curr = goal
        while curr is not None:
            path.append(curr)
            curr = parent.get(curr)
        path.reverse()

    path_cost = 0
    for i in range(len(path) - 1):
        u, v = path[i], path[i + 1]
        for neigh, w in HOSPITAL_GRAPH.get(u, []):
            if neigh == v:
                path_cost += w
                break

    exec_ms = round((time.perf_counter() - start_time) * 1000, 3)
    return {
        "algorithm": "A*",
        "heuristic": heuristic_type,
        "heuristic_label": _heuristic_label(heuristic_type),
        "start": start,
        "goal": goal,
        "path_found": path_found,
        "goal_reached": path_found,
        "path": path,
        "route": " -> ".join(path) if path else "--",
        "path_length": max(0, len(path) - 1),
        "path_cost": path_cost,
        "nodes_expanded": len(closed),
        "nodes_explored": len(closed),
        "execution_time_ms": exec_ms,
        "execution_time_sec": round(exec_ms / 1000, 4),
        "steps": step_history,
        "formula": "f(n) = g(n) + h(n)",
        "start_h": round(_h_value(start, goal, heuristic_type), 3),
    }


def find_optimal_route(start="Pharmacy", goal="Emergency", heuristic="manhattan"):
    """Single-heuristic Find Optimal Route response for the UI."""
    result = a_star_hospital(start=start, goal=goal, heuristic_type=heuristic)
    return {
        "mode": "single",
        "graph": HOSPITAL_GRAPH,
        "coordinates": {k: list(v) for k, v in COORDINATES.items()},
        "positions": HOSPITAL_POSITIONS,
        "locations": HOSPITAL_LOCATIONS,
        "start": start,
        "goal": goal,
        "result": result,
        "why_astar": {
            "g": "Actual cost from start to current node",
            "h": "Estimated cost from current node to goal",
            "f": "Total estimated cost f(n) = g(n) + h(n)",
        },
    }


def compare_heuristics(start="Pharmacy", goal="Emergency", **_legacy_kwargs):
    """
    Run A* with Zero, Manhattan, and Euclidean heuristics.
    Accepts legacy grid kwargs but uses the hospital map by default.
    """
    # Legacy call signature: compare_heuristics(grid_size, start, goal, obstacles)
    # If start/goal look like coordinates, fall back to Pharmacy->Emergency.
    if isinstance(start, (list, tuple)) and len(start) == 2 and not isinstance(start[0], str):
        start, goal = "Pharmacy", "Emergency"

    m = a_star_hospital(start, goal, "manhattan")
    e = a_star_hospital(start, goal, "euclidean")
    z = a_star_hospital(start, goal, "zero")

    comparison = [
        {
            "heuristic": "Zero",
            "heuristic_key": "zero",
            "formula": "h(n) = 0  ->  f(n) = g(n)  (UCS-like)",
            "path": z["route"],
            "path_cost": z["path_cost"],
            "path_length": z["path_length"],
            "nodes_expanded": z["nodes_expanded"],
            "time_ms": z["execution_time_ms"],
            "time_sec": z["execution_time_sec"],
            "note": "No heuristic guidance -- explores more broadly",
        },
        {
            "heuristic": "Manhattan",
            "heuristic_key": "manhattan",
            "formula": "h(n) = |Δx| + |Δy|",
            "path": m["route"],
            "path_cost": m["path_cost"],
            "path_length": m["path_length"],
            "nodes_expanded": m["nodes_expanded"],
            "time_ms": m["execution_time_ms"],
            "time_sec": m["execution_time_sec"],
            "note": "Good grid/corridor estimate -- often fewer expansions",
        },
        {
            "heuristic": "Euclidean",
            "heuristic_key": "euclidean",
            "formula": "h(n) = √(Δx² + Δy²)",
            "path": e["route"],
            "path_cost": e["path_cost"],
            "path_length": e["path_length"],
            "nodes_expanded": e["nodes_expanded"],
            "time_ms": e["execution_time_ms"],
            "time_sec": e["execution_time_sec"],
            "note": "Straight-line estimate -- informed but not always fewest nodes",
        },
    ]

    max_nodes = max(c["nodes_expanded"] for c in comparison) or 1
    max_cost = max(c["path_cost"] for c in comparison) or 1
    for c in comparison:
        c["nodes_bar_pct"] = round(100 * c["nodes_expanded"] / max_nodes)
        c["cost_bar_pct"] = round(100 * c["path_cost"] / max_cost)

    return {
        "mode": "compare",
        "scenario": "AI Emergency Hospital Route Planner",
        "graph": HOSPITAL_GRAPH,
        "coordinates": {k: list(v) for k, v in COORDINATES.items()},
        "positions": HOSPITAL_POSITIONS,
        "locations": HOSPITAL_LOCATIONS,
        "start": start,
        "goal": goal,
        "manhattan": m,
        "euclidean": e,
        "zero": z,
        "comparison": comparison,
        "educational_note": (
            "Without a heuristic (h=0), A* behaves like UCS. A good heuristic usually "
            "reduces unnecessary node expansions, but results depend on the graph and "
            "whether the heuristic is admissible/consistent -- not every heuristic always explores fewer nodes."
        ),
        # Legacy grid-shaped fields so older UI/tests don't crash
        "grid_size": DEFAULT_GRID_SIZE,
        "obstacles": DEFAULT_OBSTACLES,
    }


# ---------------------------------------------------------------------------
# Legacy grid A* (optional / backward compatible helpers)
# ---------------------------------------------------------------------------

def a_star_search(grid_size=8, start=(0, 0), goal=(7, 7), obstacles=None, heuristic_type="manhattan"):
    """Legacy grid A* retained for compatibility with older scripts."""
    start_time = time.perf_counter()
    if obstacles is None:
        obstacles = [tuple(o) for o in DEFAULT_OBSTACLES]
    else:
        obstacles = [tuple(o) for o in obstacles]
    obstacle_set = set(obstacles)
    start, goal = tuple(start), tuple(goal)

    h_func = heuristic_manhattan
    if heuristic_type == "euclidean":
        h_func = heuristic_euclidean
    elif heuristic_type == "zero":
        h_func = heuristic_zero

    counter = 0
    open_heap = []
    g_score = {start: 0}
    heapq.heappush(open_heap, (h_func(start, goal), counter, start))
    parent = {start: None}
    open_set = {start}
    closed = set()
    steps = []
    found = False
    n = 0
    dirs = [(-1, 0), (1, 0), (0, -1), (0, 1)]

    while open_heap:
        cf, _, cur = heapq.heappop(open_heap)
        if cur not in open_set:
            continue
        open_set.remove(cur)
        closed.add(cur)
        n += 1
        steps.append({
            "step": n,
            "current": list(cur),
            "g": round(g_score[cur], 1),
            "h": round(h_func(cur, goal), 1),
            "f": round(cf, 1),
        })
        if cur == goal:
            found = True
            break
        for dx, dy in dirs:
            nb = (cur[0] + dx, cur[1] + dy)
            if not (0 <= nb[0] < grid_size and 0 <= nb[1] < grid_size):
                continue
            if nb in obstacle_set or nb in closed:
                continue
            tg = g_score[cur] + 1.0
            if nb not in g_score or tg < g_score[nb]:
                parent[nb] = cur
                g_score[nb] = tg
                counter += 1
                heapq.heappush(open_heap, (tg + h_func(nb, goal), counter, nb))
                open_set.add(nb)

    path = []
    if found:
        c = goal
        while c:
            path.append(list(c))
            c = parent[c]
        path.reverse()

    return {
        "heuristic": heuristic_type,
        "path_found": found,
        "path": path,
        "path_length": len(path),
        "path_cost": max(0, len(path) - 1),
        "nodes_expanded": len(closed),
        "execution_time_ms": round((time.perf_counter() - start_time) * 1000, 3),
        "steps": steps[:40],
    }
