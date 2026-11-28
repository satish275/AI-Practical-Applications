"""
Practical 2: BFS, DFS, UCS (+ DLS Water Tank demo)
Real-life weighted road network for AI Delivery Route Planner.
"""

from collections import deque
import heapq
import time

# Realistic city road network (travel cost = time/distance units)
CITY_GRAPH = {
    "Warehouse": [("Hospital", 4), ("School", 2)],
    "Hospital": [("Railway Station", 3), ("Warehouse", 4)],
    "School": [("Mall", 6), ("Market", 3), ("Warehouse", 2)],
    "Railway Station": [("Office", 5), ("Hospital", 3)],
    "Mall": [("Market", 2), ("School", 6)],
    "Office": [("Market", 4), ("Railway Station", 5)],
    "Market": [("School", 3), ("Mall", 2), ("Office", 4)],
}

CITY_NODE_POSITIONS = {
    "Warehouse": {"x": 90, "y": 220},
    "Hospital": {"x": 280, "y": 80},
    "School": {"x": 280, "y": 320},
    "Railway Station": {"x": 480, "y": 80},
    "Mall": {"x": 480, "y": 320},
    "Office": {"x": 660, "y": 160},
    "Market": {"x": 660, "y": 300},
}

CITY_LOCATIONS = list(CITY_GRAPH.keys())

# Backward-compatible aliases used by older tests / non-UI scripts
DEFAULT_GRAPH = {
    "A": [("B", 4), ("C", 2)],
    "B": [("D", 5), ("E", 10)],
    "C": [("D", 8), ("F", 3)],
    "D": [("G", 6)],
    "E": [("G", 2)],
    "F": [("D", 2), ("G", 7)],
    "G": [],
}

DEFAULT_NODE_POSITIONS = {
    "A": {"x": 80, "y": 200},
    "B": {"x": 240, "y": 100},
    "C": {"x": 240, "y": 300},
    "D": {"x": 420, "y": 180},
    "E": {"x": 420, "y": 80},
    "F": {"x": 420, "y": 320},
    "G": {"x": 580, "y": 200},
}


def parse_graph_input(graph_text):
    """Parse edge text (U V W) or return CITY_GRAPH when empty."""
    if not graph_text or not graph_text.strip():
        return {k: list(v) for k, v in CITY_GRAPH.items()}

    graph = {}
    for line in graph_text.strip().split("\n"):
        parts = line.strip().replace(",", " ").split()
        if len(parts) >= 2:
            u, v = parts[0], parts[1]
            # Keep letter-only nodes uppercase for legacy A..G graphs
            if len(u) == 1 and u.isalpha():
                u = u.upper()
            if len(v) == 1 and v.isalpha():
                v = v.upper()
            w = float(parts[2]) if len(parts) >= 3 else 1.0
            graph.setdefault(u, [])
            graph.setdefault(v, [])
            graph[u].append((v, w))
    return graph if graph else {k: list(v) for k, v in CITY_GRAPH.items()}


def _path_cost(graph, path):
    cost = 0
    for i in range(len(path) - 1):
        u, v = path[i], path[i + 1]
        for neighbor, weight in graph.get(u, []):
            if neighbor == v:
                cost += weight
                break
    return cost


def _reconstruct(parent, start, goal):
    if goal not in parent:
        return []
    path = []
    curr = goal
    while curr is not None:
        path.append(curr)
        curr = parent.get(curr)
    path.reverse()
    return path if path and path[0] == start else []


def breadth_first_search(graph, start, goal):
    start_time = time.perf_counter()
    queue = deque([start])
    visited = {start}
    parent = {start: None}
    step_history = []
    step_num = 0

    while queue:
        step_num += 1
        current = queue.popleft()
        step_history.append({
            "step": step_num,
            "current_node": current,
            "frontier": list(queue),
            "visited": list(visited),
        })
        if current == goal:
            break
        for neighbor, _weight in sorted(graph.get(current, []), key=lambda x: x[0]):
            if neighbor not in visited:
                visited.add(neighbor)
                parent[neighbor] = current
                queue.append(neighbor)

    path = _reconstruct(parent, start, goal)
    exec_time_ms = round((time.perf_counter() - start_time) * 1000, 3)
    return {
        "algorithm": "Breadth-First Search (BFS)",
        "short_name": "BFS",
        "path": path,
        "path_cost": _path_cost(graph, path),
        "path_length": max(0, len(path) - 1),
        "nodes_explored": len(visited),
        "execution_time_ms": exec_time_ms,
        "execution_time_sec": round(exec_time_ms / 1000, 4),
        "goal_reached": bool(path and path[-1] == goal),
        "steps": step_history,
    }


def depth_first_search(graph, start, goal):
    start_time = time.perf_counter()
    stack = [start]
    visited = set()
    parent = {start: None}
    step_history = []
    step_num = 0

    while stack:
        step_num += 1
        current = stack.pop()
        if current in visited:
            continue
        visited.add(current)
        step_history.append({
            "step": step_num,
            "current_node": current,
            "frontier": list(stack),
            "visited": list(visited),
        })
        if current == goal:
            break
        neighbors = sorted(graph.get(current, []), key=lambda x: x[0], reverse=True)
        for neighbor, _weight in neighbors:
            if neighbor not in visited:
                parent[neighbor] = current
                stack.append(neighbor)

    path = _reconstruct(parent, start, goal) if goal in visited else []
    exec_time_ms = round((time.perf_counter() - start_time) * 1000, 3)
    return {
        "algorithm": "Depth-First Search (DFS)",
        "short_name": "DFS",
        "path": path,
        "path_cost": _path_cost(graph, path),
        "path_length": max(0, len(path) - 1),
        "nodes_explored": len(visited),
        "execution_time_ms": exec_time_ms,
        "execution_time_sec": round(exec_time_ms / 1000, 4),
        "goal_reached": bool(path and path[-1] == goal),
        "steps": step_history,
    }


def uniform_cost_search(graph, start, goal):
    start_time = time.perf_counter()
    counter = 0
    pq = [(0, counter, start, [start])]
    best = {}
    step_history = []
    step_num = 0
    optimal_path = []
    optimal_cost = 0

    while pq:
        step_num += 1
        cost, _, current, path = heapq.heappop(pq)
        if current in best and best[current] <= cost:
            continue
        best[current] = cost
        step_history.append({
            "step": step_num,
            "current_node": current,
            "current_cost": cost,
            "frontier": [{"node": item[2], "cost": item[0]} for item in pq],
            "visited": list(best.keys()),
        })
        if current == goal:
            optimal_path = path
            optimal_cost = cost
            break
        for neighbor, weight in sorted(graph.get(current, []), key=lambda x: x[0]):
            new_cost = cost + weight
            if neighbor not in best or new_cost < best[neighbor]:
                counter += 1
                heapq.heappush(pq, (new_cost, counter, neighbor, path + [neighbor]))

    exec_time_ms = round((time.perf_counter() - start_time) * 1000, 3)
    return {
        "algorithm": "Uniform-Cost Search (UCS)",
        "short_name": "UCS",
        "path": optimal_path,
        "path_cost": optimal_cost,
        "path_length": max(0, len(optimal_path) - 1),
        "nodes_explored": len(best),
        "execution_time_ms": exec_time_ms,
        "execution_time_sec": round(exec_time_ms / 1000, 4),
        "goal_reached": bool(optimal_path and optimal_path[-1] == goal),
        "steps": step_history,
    }


def run_single_search(algorithm="ucs", start="Warehouse", goal="Market", graph_text=None):
    """Run one algorithm for the Find Route button."""
    graph = parse_graph_input(graph_text)
    algo = (algorithm or "ucs").strip().lower()
    if algo == "bfs":
        result = breadth_first_search(graph, start, goal)
    elif algo == "dfs":
        result = depth_first_search(graph, start, goal)
    else:
        result = uniform_cost_search(graph, start, goal)
    return {
        "mode": "single",
        "graph": graph,
        "positions": CITY_NODE_POSITIONS if start in CITY_GRAPH else DEFAULT_NODE_POSITIONS,
        "locations": list(graph.keys()),
        "start": start,
        "goal": goal,
        "result": result,
    }


def run_all_searches(graph_text=None, start="Warehouse", goal="Market"):
    """Compare BFS, DFS, and UCS side-by-side (syllabus requirement)."""
    # Legacy letter nodes still supported
    if start and len(start) == 1 and start.isalpha() and goal and len(goal) == 1:
        graph = parse_graph_input(graph_text) if graph_text else DEFAULT_GRAPH
        start = start.upper()
        goal = goal.upper()
        positions = DEFAULT_NODE_POSITIONS
    else:
        graph = parse_graph_input(graph_text)
        positions = CITY_NODE_POSITIONS if start in CITY_GRAPH else DEFAULT_NODE_POSITIONS

    bfs_res = breadth_first_search(graph, start, goal)
    dfs_res = depth_first_search(graph, start, goal)
    ucs_res = uniform_cost_search(graph, start, goal)

    comparison_table = [
        {
            "algorithm": "BFS",
            "data_structure": "Queue (FIFO)",
            "path": " -> ".join(bfs_res["path"]) if bfs_res["path"] else "--",
            "path_cost": bfs_res["path_cost"],
            "path_length": bfs_res["path_length"],
            "nodes_explored": bfs_res["nodes_explored"],
            "time_ms": bfs_res["execution_time_ms"],
            "optimal_cost": "No (fewest hops)",
        },
        {
            "algorithm": "DFS",
            "data_structure": "Stack (LIFO)",
            "path": " -> ".join(dfs_res["path"]) if dfs_res["path"] else "--",
            "path_cost": dfs_res["path_cost"],
            "path_length": dfs_res["path_length"],
            "nodes_explored": dfs_res["nodes_explored"],
            "time_ms": dfs_res["execution_time_ms"],
            "optimal_cost": "No",
        },
        {
            "algorithm": "UCS",
            "data_structure": "Priority Queue",
            "path": " -> ".join(ucs_res["path"]) if ucs_res["path"] else "--",
            "path_cost": ucs_res["path_cost"],
            "path_length": ucs_res["path_length"],
            "nodes_explored": ucs_res["nodes_explored"],
            "time_ms": ucs_res["execution_time_ms"],
            "optimal_cost": "Yes (optimal cost)",
        },
    ]

    return {
        "mode": "compare",
        "graph": graph,
        "positions": positions,
        "locations": CITY_LOCATIONS,
        "start": start,
        "goal": goal,
        "bfs": bfs_res,
        "dfs": dfs_res,
        "ucs": ucs_res,
        "comparison": comparison_table,
    }


# ---------------------------------------------------------------------------
# DLS Water Tank (Depth-Limited Search) -- display-only real-life demo
# ---------------------------------------------------------------------------

def depth_limited_search_water_tank(limit=6, goal=4, capacity_a=5, capacity_b=3, start_a=0, start_b=0):
    """
    Classic water-tank / jug problem solved with Depth-Limited Search (DLS).
    Supports customizable capacity, target water goal, initial state, and depth limit.
    Includes animated flow types and sensory signal indicators.
    """
    limit = int(limit)
    goal = int(goal)
    capacity_a = int(capacity_a)
    capacity_b = int(capacity_b)
    start_a = max(0, min(capacity_a, int(start_a)))
    start_b = max(0, min(capacity_b, int(start_b)))
    start = (start_a, start_b)
    start_time = time.perf_counter()

    def actions(state):
        a, b = state
        outs = []
        # Inflow / Add Water
        if a < capacity_a:
            outs.append(((capacity_a, b), f"Fill Tank A (+{capacity_a - a}L)", "inflow_a", capacity_a - a))
        if b < capacity_b:
            outs.append(((a, capacity_b), f"Fill Tank B (+{capacity_b - b}L)", "inflow_b", capacity_b - b))
        # Outflow / Remove Water
        if a > 0:
            outs.append(((0, b), f"Empty Tank A (-{a}L)", "outflow_a", a))
        if b > 0:
            outs.append(((a, 0), f"Empty Tank B (-{b}L)", "outflow_b", b))
        # Pour between tanks
        if a > 0 and b < capacity_b:
            pour_ab = min(a, capacity_b - b)
            outs.append(((a - pour_ab, b + pour_ab), f"Pour Tank A -> Tank B ({pour_ab}L)", "pour_ab", pour_ab))
        if b > 0 and a < capacity_a:
            pour_ba = min(b, capacity_a - a)
            outs.append(((a + pour_ba, b - pour_ba), f"Pour Tank B -> Tank A ({pour_ba}L)", "pour_ba", pour_ba))
        return outs

    tree_nodes = []
    cutoff_hit = False

    def dls(state, depth, path, action_records, visited):
        nonlocal cutoff_hit
        curr_depth = len(path) - 1
        tree_nodes.append({
            "depth": curr_depth,
            "state": state,
            "is_goal": state[0] == goal or state[1] == goal,
        })
        if state[0] == goal:
            return path[:], action_records[:]
        if depth == 0:
            cutoff_hit = True
            return None

        for nxt, act_text, flow_type, flow_amt in actions(state):
            if nxt in visited:
                continue
            visited.add(nxt)
            path.append(nxt)
            action_records.append({"action": act_text, "flow": flow_type, "amount": flow_amt})
            found = dls(nxt, depth - 1, path, action_records, visited)
            if found:
                return found
            path.pop()
            action_records.pop()
            visited.remove(nxt)
        return None

    visited = {start}
    result = dls(start, limit, [start], [], visited)
    exec_ms = round((time.perf_counter() - start_time) * 1000, 3)

    if not result:
        return {
            "title": "DLS Animated Water Tank Example",
            "problem": f"Measure exactly {goal}L using Tank A ({capacity_a}L) and Tank B ({capacity_b}L) within depth limit {limit}",
            "limit": limit,
            "goal": goal,
            "capacity_a": capacity_a,
            "capacity_b": capacity_b,
            "initial_state": {"tank_a": start_a, "tank_b": start_b},
            "success": False,
            "cutoff": cutoff_hit,
            "signal": "CUTOFF_ALERT",
            "signal_color": "red",
            "signal_label": f"DEPTH CUTOFF: No plan within limit d={limit}",
            "message": f"No solution found within depth limit {limit}. Increase the depth limit to allow DLS to explore deeper branches.",
            "steps": [],
            "nodes_explored": len(tree_nodes),
            "execution_time_ms": exec_ms,
        }

    states, action_records = result
    steps = []
    for i, st in enumerate(states):
        rec = action_records[i - 1] if i > 0 else {"action": "Initial State", "flow": "idle", "amount": 0}
        flow_type = rec["flow"]
        # Determine signal based on state & action
        if st[0] == goal:
            sig = "TARGET_REACHED"
            sig_col = "green"
            sig_lbl = f"SAFE: Target {goal}L Achieved in Tank A!"
        elif st[0] == capacity_a or st[1] == capacity_b:
            sig = "LIMIT_ALERT"
            sig_col = "red"
            sig_lbl = "HIGH LEVEL ALERT: Tank at 100% capacity"
        elif flow_type.startswith("inflow"):
            sig = "ADDING_WATER"
            sig_col = "amber"
            sig_lbl = "VALVE OPEN: Adding water (Inflow active)"
        elif flow_type.startswith("outflow"):
            sig = "REMOVING_WATER"
            sig_col = "amber"
            sig_lbl = "VALVE OPEN: Removing water (Drain active)"
        elif flow_type.startswith("pour"):
            sig = "TRANSFERRING"
            sig_col = "amber"
            sig_lbl = "TRANSFER VALVE: Pouring water between tanks"
        elif st[0] == 0 and st[1] == 0:
            sig = "EMPTY"
            sig_col = "blue"
            sig_lbl = "SYSTEM READY: Tanks empty"
        else:
            sig = "NORMAL"
            sig_col = "blue"
            sig_lbl = "STANDBY: Stable water level"

        steps.append({
            "step": i,
            "tank_a": st[0],
            "tank_b": st[1],
            "tank_a_pct": round((st[0] / capacity_a) * 100, 1),
            "tank_b_pct": round((st[1] / capacity_b) * 100, 1),
            "action": rec["action"],
            "flow": flow_type,
            "flow_amount": rec["amount"],
            "signal": sig,
            "signal_color": sig_col,
            "signal_label": sig_lbl,
            "description": f"Tank A: {st[0]}L / {capacity_a}L, Tank B: {st[1]}L / {capacity_b}L",
        })

    return {
        "title": "DLS Animated Water Tank Example",
        "problem": f"Measure exactly {goal}L using Tank A ({capacity_a}L) and Tank B ({capacity_b}L) (Depth-Limited Search)",
        "real_life": "Automated Municipal Water Supply: Depth-Limited Search controls intake and drain valves to dispense exact target volume without calibrated flow meters.",
        "limit": limit,
        "goal": f"{goal} litres in Tank A",
        "goal_litres": goal,
        "capacity_a": capacity_a,
        "capacity_b": capacity_b,
        "initial_state": {"tank_a": start_a, "tank_b": start_b},
        "success": True,
        "signal": "TARGET_REACHED",
        "signal_color": "green",
        "signal_label": f"TARGET ACHIEVED: Exactly {goal}L measured in Tank A",
        "final_state": {"tank_a": states[-1][0], "tank_b": states[-1][1]},
        "depth_used": len(action_records),
        "nodes_explored": len(tree_nodes),
        "steps": steps,
        "action_sequence": [r["action"] for r in action_records],
        "execution_time_ms": exec_ms,
        "output_summary": (
            f"DLS (limit={limit}) found optimal valve sequence of {len(action_records)} actions. "
            f"Final state: Tank A = {states[-1][0]}L ({round(states[-1][0]/capacity_a*100)}%), "
            f"Tank B = {states[-1][1]}L ({round(states[-1][1]/capacity_b*100)}%). Target {goal}L successfully reached!"
        ),
    }
