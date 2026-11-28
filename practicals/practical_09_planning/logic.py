"""
Practical 9: AI Warehouse Robot Planner
STRIPS operators + Goal-Stack Planning on a user-configurable warehouse grid.

Educational demo: generate a plan (MOVE / PICK / DELIVER / return), then execute
cell-by-cell in the UI.
"""

import time
from collections import deque


# =============================================================================
# STRIPS ACTION SCHEMA
# =============================================================================

class StripsAction:
    def __init__(self, name, preconditions, add_effects, delete_effects, description="", meta=None):
        self.name = name
        self.preconditions = set(preconditions)
        self.add_effects = set(add_effects)
        self.delete_effects = set(delete_effects)
        self.description = description
        self.meta = meta or {}

    def is_applicable(self, current_state):
        return self.preconditions.issubset(current_state)

    def apply(self, current_state):
        return (current_state - self.delete_effects) | self.add_effects

    def to_dict(self):
        return {
            "name": self.name,
            "preconditions": sorted(self.preconditions),
            "add_effects": sorted(self.add_effects),
            "delete_effects": sorted(self.delete_effects),
            "description": self.description,
            "meta": self.meta,
        }


STRIPS_TEMPLATES = {
    "MOVE": {
        "preconditions": ["At(Robot, Current)"],
        "add": ["At(Robot, Next)"],
        "delete": ["At(Robot, Current)"],
        "note": "Robot moves one cell (or along a corridor segment).",
    },
    "PICK": {
        "preconditions": ["At(Robot, PackageLocation)", "At(Package, PackageLocation)", "Free(Robot)"],
        "add": ["Holding(Robot, Package)"],
        "delete": ["At(Package, PackageLocation)", "Free(Robot)"],
        "note": "Robot picks the package at its current cell.",
    },
    "DELIVER": {
        "preconditions": ["At(Robot, Delivery)", "Holding(Robot, Package)"],
        "add": ["Delivered(Package)", "Free(Robot)"],
        "delete": ["Holding(Robot, Package)"],
        "note": "Robot drops the package at the delivery cell.",
    },
}


# =============================================================================
# GRID HELPERS
# =============================================================================

def _parse_cell(value, default=(1, 1)):
    """Accept '(r,c)', 'r,c', [r,c], (r,c). 1-indexed rows/cols."""
    if value is None:
        return default
    if isinstance(value, (list, tuple)) and len(value) >= 2:
        return int(value[0]), int(value[1])
    s = str(value).strip().replace(" ", "")
    s = s.strip("()")
    parts = s.split(",")
    if len(parts) >= 2:
        return int(parts[0]), int(parts[1])
    return default


def _parse_obstacles(raw, rows, cols):
    obstacles = set()
    if not raw:
        return obstacles
    if isinstance(raw, str):
        # "(2,2), (3,2), (4,2), (4,3)"
        chunks = raw.replace(";", ",").split(")")
        for ch in chunks:
            ch = ch.strip().strip(",").strip()
            if not ch:
                continue
            if "(" in ch:
                ch = ch[ch.find("(") + 1 :]
            parts = [p.strip() for p in ch.split(",") if p.strip()]
            if len(parts) >= 2:
                try:
                    r, c = int(parts[0]), int(parts[1])
                    if 1 <= r <= rows and 1 <= c <= cols:
                        obstacles.add((r, c))
                except ValueError:
                    pass
        return obstacles
    if isinstance(raw, list):
        for item in raw:
            obstacles.add(_parse_cell(item, (0, 0)))
        return {o for o in obstacles if 1 <= o[0] <= rows and 1 <= o[1] <= cols}
    return obstacles


def _neighbors(cell, rows, cols, obstacles):
    r, c = cell
    for dr, dc in ((-1, 0), (1, 0), (0, -1), (0, 1)):
        nr, nc = r + dr, c + dc
        if 1 <= nr <= rows and 1 <= nc <= cols and (nr, nc) not in obstacles:
            yield (nr, nc)


def bfs_path(start, goal, rows, cols, obstacles):
    """Shortest 4-connected path avoiding obstacles. Returns list of cells including start & goal."""
    if start == goal:
        return [start]
    if start in obstacles or goal in obstacles:
        return None
    q = deque([start])
    parent = {start: None}
    while q:
        cur = q.popleft()
        if cur == goal:
            path = []
            while cur is not None:
                path.append(cur)
                cur = parent[cur]
            path.reverse()
            return path
        for nxt in _neighbors(cur, rows, cols, obstacles):
            if nxt not in parent:
                parent[nxt] = cur
                q.append(nxt)
    return None


def _cell_str(cell):
    return f"({cell[0]},{cell[1]})"


# =============================================================================
# GOAL-STACK WAREHOUSE PLANNER
# =============================================================================

def plan_warehouse_grid(payload=None):
    """
    Goal-stack style warehouse planning on a grid.

    Goals (stack top first for display of compound goal):
      Delivered(Package) ∧ At(Robot, Charging/Start)

    Decomposition:
      Delivered -> need DELIVER -> need Holding + At(Delivery)
      Holding   -> need PICK    -> need At(Package)
      Then return path to base.
    """
    t0 = time.perf_counter()
    payload = payload or {}

    rows = int(payload.get("rows", payload.get("grid_rows", 7)) or 7)
    cols = int(payload.get("cols", payload.get("grid_cols", 7)) or 7)
    rows = max(5, min(rows, 12))
    cols = max(5, min(cols, 12))

    robot = _parse_cell(payload.get("robot_start") or payload.get("start"), (1, 1))
    package = _parse_cell(payload.get("package") or payload.get("package_location"), (2, 5))
    delivery = _parse_cell(payload.get("delivery") or payload.get("delivery_location"), (6, 6))
    obstacles = _parse_obstacles(
        payload.get("obstacles", "(2,2), (3,2), (4,2), (4,3)"),
        rows, cols,
    )
    # Robot/package/delivery cannot be obstacles
    obstacles.discard(robot)
    obstacles.discard(package)
    obstacles.discard(delivery)

    goal_mode = (payload.get("goal") or "deliver_return").strip().lower()
    return_to_base = goal_mode in ("deliver_return", "deliver package + return to base", "return")

    planning_trace = []
    actions = []  # list of dicts for UI
    backtracks = 0

    planning_trace.append({
        "step": 1,
        "title": "Goal selected",
        "detail": "Delivered(Package)" + (" AND At(Robot, Charging/Start)" if return_to_base else ""),
    })
    planning_trace.append({
        "step": 2,
        "title": "Required action",
        "detail": "DELIVER -- but preconditions At(Robot, Delivery) and Holding(Package) are missing.",
    })
    planning_trace.append({
        "step": 3,
        "title": "Sub-goals pushed",
        "detail": "Holding(Package)  *  At(Robot, Delivery)",
    })
    planning_trace.append({
        "step": 4,
        "title": "Required action for Holding",
        "detail": "PICK -- requires At(Robot, PackageLocation).",
    })

    # Phase A: path robot -> package
    path_to_pkg = bfs_path(robot, package, rows, cols, obstacles)
    if path_to_pkg is None:
        return _fail_result(rows, cols, robot, package, delivery, obstacles, t0,
                            "No path from robot start to package (blocked by obstacles).")

    planning_trace.append({
        "step": 5,
        "title": "Generate movement to package",
        "detail": f"Path { _cell_str(robot) } -> { _cell_str(package) } ({len(path_to_pkg)-1} MOVE steps).",
    })

    for a, b in zip(path_to_pkg, path_to_pkg[1:]):
        actions.append(_move_action(a, b, carrying=False))

    # Phase B: PICK
    actions.append({
        "type": "PICK",
        "name": "PICK PACKAGE",
        "from": package,
        "to": package,
        "carrying": True,
        "preconditions": [
            f"At(Robot, {_cell_str(package)})",
            f"At(Package, {_cell_str(package)})",
            "Free(Robot)",
        ],
        "add_effects": ["Holding(Robot, Package)"],
        "delete_effects": [f"At(Package, {_cell_str(package)})", "Free(Robot)"],
        "description": f"Pick package at {_cell_str(package)}",
    })
    planning_trace.append({"step": 6, "title": "Package picked [OK]", "detail": "Holding(Package) achieved."})

    # Phase C: path package -> delivery (robot carries; package cell is free for walking)
    path_to_del = bfs_path(package, delivery, rows, cols, obstacles)
    if path_to_del is None:
        return _fail_result(rows, cols, robot, package, delivery, obstacles, t0,
                            "No path from package to delivery (blocked by obstacles).")

    planning_trace.append({
        "step": 7,
        "title": "Generate movement to delivery (carrying)",
        "detail": f"Path { _cell_str(package) } -> { _cell_str(delivery) } ({len(path_to_del)-1} MOVE steps).",
    })
    for a, b in zip(path_to_del, path_to_del[1:]):
        actions.append(_move_action(a, b, carrying=True))

    # Phase D: DELIVER
    actions.append({
        "type": "DELIVER",
        "name": "DELIVER PACKAGE",
        "from": delivery,
        "to": delivery,
        "carrying": False,
        "preconditions": [
            f"At(Robot, {_cell_str(delivery)})",
            "Holding(Robot, Package)",
        ],
        "add_effects": ["Delivered(Package)", "Free(Robot)"],
        "delete_effects": ["Holding(Robot, Package)"],
        "description": f"Deliver package at {_cell_str(delivery)}",
    })
    planning_trace.append({"step": 8, "title": "Package delivered [OK]", "detail": "Delivered(Package) achieved."})

    # Phase E: return to base
    if return_to_base:
        path_home = bfs_path(delivery, robot, rows, cols, obstacles)
        if path_home is None:
            backtracks += 1
            return _fail_result(rows, cols, robot, package, delivery, obstacles, t0,
                                "Package delivered but no path back to charging/base.")
        planning_trace.append({
            "step": 9,
            "title": "Return-to-base subgoal",
            "detail": f"Path { _cell_str(delivery) } -> { _cell_str(robot) } ({len(path_home)-1} MOVE steps).",
        })
        for a, b in zip(path_home, path_home[1:]):
            actions.append(_move_action(a, b, carrying=False))
        planning_trace.append({
            "step": 10,
            "title": "Return-to-base goal achieved [OK]",
            "detail": f"At(Robot, {_cell_str(robot)})",
        })
    else:
        planning_trace.append({
            "step": 9,
            "title": "Goal complete (no return)",
            "detail": "Delivered(Package) only -- robot stays at delivery.",
        })

    # Number actions for UI
    for i, act in enumerate(actions, 1):
        act["step"] = i
        if act["type"] == "MOVE":
            act["label"] = f"MOVE  {_cell_str(act['from'])} -> {_cell_str(act['to'])}"
        else:
            act["label"] = act["name"]

    move_n = sum(1 for a in actions if a["type"] == "MOVE")
    pick_n = sum(1 for a in actions if a["type"] == "PICK")
    deliver_n = sum(1 for a in actions if a["type"] == "DELIVER")

    # Execution frames for animation
    frames = _build_frames(actions, robot, package, delivery, rows, cols, obstacles)

    goal_stack = [
        f"At(Robot, {_cell_str(robot)})" if return_to_base else None,
        "Delivered(Package)",
    ]
    goal_stack = [g for g in goal_stack if g]

    return {
        "app": "warehouse_grid",
        "success": True,
        "title": "AI Warehouse Robot Planner",
        "problem_type": "warehouse_grid",
        "config": {
            "rows": rows,
            "cols": cols,
            "robot_start": list(robot),
            "package": list(package),
            "delivery": list(delivery),
            "obstacles": [list(o) for o in sorted(obstacles)],
            "goal": "Deliver Package + Return to Base" if return_to_base else "Deliver Package Only",
        },
        "grid": {
            "rows": rows,
            "cols": cols,
            "robot": list(robot),
            "package": list(package),
            "delivery": list(delivery),
            "obstacles": [list(o) for o in sorted(obstacles)],
        },
        "plan": [a["label"] for a in actions],
        "actions": actions,
        "plan_length": len(actions),
        "frames": frames,
        "planning_trace": planning_trace,
        "goal_stack": goal_stack,
        "strips_templates": STRIPS_TEMPLATES,
        "statistics": {
            "initial_position": _cell_str(robot),
            "package_position": _cell_str(package),
            "delivery_position": _cell_str(delivery),
            "obstacles": len(obstacles),
            "total_actions": len(actions),
            "movement_actions": move_n,
            "pick_operations": pick_n,
            "deliver_operations": deliver_n,
            "backtracking": backtracks,
            "goal_status": "ACHIEVED",
        },
        "execution_time_ms": round((time.perf_counter() - t0) * 1000, 3),
        # Legacy fields for older UI / tests
        "trace": [
            {
                "step": a["step"],
                "action": a["label"],
                "description": a.get("description", ""),
                "preconditions": a.get("preconditions", []),
                "add_effects": a.get("add_effects", []),
                "del_effects": a.get("delete_effects", []),
            }
            for a in actions
        ],
        "initial_state": [
            f"At(Robot, {_cell_str(robot)})",
            f"At(Package, {_cell_str(package)})",
            "Free(Robot)",
        ],
        "goal_state": (
            ["Delivered(Package)", f"At(Robot, {_cell_str(robot)})"]
            if return_to_base else ["Delivered(Package)"]
        ),
    }


def _move_action(a, b, carrying=False):
    return {
        "type": "MOVE",
        "name": f"MOVE {_cell_str(a)} -> {_cell_str(b)}",
        "from": a,
        "to": b,
        "carrying": carrying,
        "preconditions": [f"At(Robot, {_cell_str(a)})"],
        "add_effects": [f"At(Robot, {_cell_str(b)})"],
        "delete_effects": [f"At(Robot, {_cell_str(a)})"],
        "description": (
            f"Move with package {_cell_str(a)} -> {_cell_str(b)}"
            if carrying else f"Move {_cell_str(a)} -> {_cell_str(b)}"
        ),
    }


def _build_frames(actions, robot, package, delivery, rows, cols, obstacles):
    """One animation frame per action (and an initial frame)."""
    robot_pos = robot
    package_pos = package
    holding = False
    delivered = False
    frames = [{
        "step": 0,
        "action": "INITIAL STATE",
        "robot": list(robot_pos),
        "package": list(package_pos),
        "holding": False,
        "delivered": False,
        "status": "READY",
        "package_status": "WAITING",
        "progress": 0,
    }]
    total = max(len(actions), 1)
    for i, act in enumerate(actions, 1):
        if act["type"] == "MOVE":
            robot_pos = tuple(act["to"])
            if holding and not delivered:
                package_pos = robot_pos
            status = "MOVING (CARRYING)" if holding else "MOVING"
            pkg_status = "CARRYING" if holding else ("DELIVERED" if delivered else "WAITING")
        elif act["type"] == "PICK":
            holding = True
            package_pos = robot_pos
            status = "PICKING"
            pkg_status = "CARRYING"
        elif act["type"] == "DELIVER":
            holding = False
            delivered = True
            package_pos = delivery
            status = "DELIVERING"
            pkg_status = "DELIVERED"
        else:
            status = "ACTING"
            pkg_status = "CARRYING" if holding else ("DELIVERED" if delivered else "WAITING")

        frames.append({
            "step": i,
            "action": act["label"],
            "type": act["type"],
            "robot": list(robot_pos),
            "package": list(package_pos),
            "holding": holding,
            "delivered": delivered,
            "status": status,
            "package_status": pkg_status,
            "progress": round(100 * i / total, 1),
            "preconditions": act.get("preconditions", []),
            "add_effects": act.get("add_effects", []),
            "delete_effects": act.get("delete_effects", []),
        })
    return frames


def _fail_result(rows, cols, robot, package, delivery, obstacles, t0, message):
    return {
        "app": "warehouse_grid",
        "success": False,
        "title": "AI Warehouse Robot Planner",
        "problem_type": "warehouse_grid",
        "error": message,
        "plan": [],
        "actions": [],
        "plan_length": 0,
        "frames": [],
        "planning_trace": [{"step": 1, "title": "Planning failed", "detail": message}],
        "strips_templates": STRIPS_TEMPLATES,
        "config": {
            "rows": rows, "cols": cols,
            "robot_start": list(robot), "package": list(package),
            "delivery": list(delivery),
            "obstacles": [list(o) for o in sorted(obstacles)],
        },
        "grid": {
            "rows": rows, "cols": cols,
            "robot": list(robot), "package": list(package),
            "delivery": list(delivery),
            "obstacles": [list(o) for o in sorted(obstacles)],
        },
        "statistics": {
            "initial_position": _cell_str(robot),
            "package_position": _cell_str(package),
            "delivery_position": _cell_str(delivery),
            "obstacles": len(obstacles),
            "total_actions": 0,
            "movement_actions": 0,
            "pick_operations": 0,
            "deliver_operations": 0,
            "backtracking": 1,
            "goal_status": "FAILED",
        },
        "execution_time_ms": round((time.perf_counter() - t0) * 1000, 3),
        "trace": [],
        "initial_state": [],
        "goal_state": [],
    }


# =============================================================================
# LEGACY: named-location warehouse + Blocks World (kept for tests / syllabus)
# =============================================================================

def get_warehouse_actions():
    locations = ["Storage", "Dock_1", "Dock_2", "Charging_Bay"]
    packages = ["Package_A", "Package_B"]
    actions = []
    for loc1 in locations:
        for loc2 in locations:
            if loc1 != loc2:
                actions.append(StripsAction(
                    name=f"MOVE({loc1}, {loc2})",
                    preconditions=[f"RobotAt({loc1})"],
                    add_effects=[f"RobotAt({loc2})"],
                    delete_effects=[f"RobotAt({loc1})"],
                    description=f"Robot traverses transit corridor from {loc1} to {loc2}",
                ))
    for pkg in packages:
        for loc in locations:
            actions.append(StripsAction(
                name=f"PICK({pkg}, {loc})",
                preconditions=[f"RobotAt({loc})", f"At({pkg}, {loc})", "RobotHandEmpty"],
                add_effects=[f"Holding({pkg})"],
                delete_effects=[f"At({pkg}, {loc})", "RobotHandEmpty"],
                description=f"Robot gripper grasps {pkg} at {loc}",
            ))
            actions.append(StripsAction(
                name=f"DROP({pkg}, {loc})",
                preconditions=[f"RobotAt({loc})", f"Holding({pkg})"],
                add_effects=[f"At({pkg}, {loc})", "RobotHandEmpty"],
                delete_effects=[f"Holding({pkg})"],
                description=f"Robot deposits {pkg} at designated bay {loc}",
            ))
    return actions


def get_blocks_world_actions():
    blocks = ["A", "B", "C"]
    actions = []
    for b in blocks:
        actions.append(StripsAction(
            name=f"PickUp({b})",
            preconditions=[f"Clear({b})", f"OnTable({b})", "ArmEmpty"],
            add_effects=[f"Holding({b})"],
            delete_effects=[f"Clear({b})", f"OnTable({b})", "ArmEmpty"],
            description=f"Arm lifts block {b} off the table",
        ))
        actions.append(StripsAction(
            name=f"PutDown({b})",
            preconditions=[f"Holding({b})"],
            add_effects=[f"Clear({b})", f"OnTable({b})", "ArmEmpty"],
            delete_effects=[f"Holding({b})"],
            description=f"Arm places block {b} onto the table",
        ))
    for b in blocks:
        for target in blocks:
            if b != target:
                actions.append(StripsAction(
                    name=f"Stack({b}, {target})",
                    preconditions=[f"Holding({b})", f"Clear({target})"],
                    add_effects=[f"On({b}, {target})", f"Clear({b})", "ArmEmpty"],
                    delete_effects=[f"Holding({b})", f"Clear({target})"],
                    description=f"Arm stacks block {b} on top of block {target}",
                ))
                actions.append(StripsAction(
                    name=f"Unstack({b}, {target})",
                    preconditions=[f"On({b}, {target})", f"Clear({b})", "ArmEmpty"],
                    add_effects=[f"Holding({b})", f"Clear({target})"],
                    delete_effects=[f"On({b}, {target})", f"Clear({b})", "ArmEmpty"],
                    description=f"Arm removes block {b} from on top of {target}",
                ))
    return actions


def forward_state_space_planner(initial_state, goal_state, actions, max_depth=12):
    start_time = time.perf_counter()
    initial_fset = frozenset(initial_state)
    goal_set = set(goal_state)
    queue = deque([(initial_fset, [])])
    visited = {initial_fset}

    while queue:
        curr_fset, plan = queue.popleft()
        curr_state = set(curr_fset)
        if goal_set.issubset(curr_state):
            exec_time_ms = round((time.perf_counter() - start_time) * 1000, 3)
            simulation_trace = [{
                "step": 0, "action": "INITIAL_STATE",
                "state": sorted(list(initial_state)),
                "preconditions": [], "add_effects": [], "del_effects": [],
            }]
            st = set(initial_state)
            for idx, act in enumerate(plan, 1):
                st = act.apply(st)
                simulation_trace.append({
                    "step": idx,
                    "action": act.name,
                    "description": act.description,
                    "preconditions": sorted(act.preconditions),
                    "add_effects": sorted(act.add_effects),
                    "del_effects": sorted(act.delete_effects),
                    "state": sorted(st),
                })
            return {
                "success": True,
                "plan_length": len(plan),
                "plan": [act.name for act in plan],
                "trace": simulation_trace,
                "execution_time_ms": exec_time_ms,
            }
        if len(plan) >= max_depth:
            continue
        for act in actions:
            if act.is_applicable(curr_state):
                next_fset = frozenset(act.apply(curr_state))
                if next_fset not in visited:
                    visited.add(next_fset)
                    queue.append((next_fset, plan + [act]))

    return {
        "success": False, "plan_length": 0, "plan": [], "trace": [],
        "execution_time_ms": round((time.perf_counter() - start_time) * 1000, 3),
    }


def run_planning_problem(problem_type="warehouse", item=None, start=None, **kwargs):
    """
    Unified entry:
      - warehouse_grid / grid  -> new grid STRIPS + goal-stack planner (default UI)
      - warehouse              -> legacy named-location planner
      - blocks_world           -> classical blocks world
    """
    problem_type = (problem_type or "warehouse_grid").strip().lower()

    # New grid UI sends rows/robot_start/package/etc.
    if problem_type in ("warehouse_grid", "grid") or any(
        k in kwargs for k in ("rows", "robot_start", "package", "delivery", "obstacles")
    ):
        payload = dict(kwargs)
        if item:
            payload.setdefault("package", item)
        if start:
            payload.setdefault("robot_start", start)
        return plan_warehouse_grid(payload)

    if problem_type == "warehouse":
        item = (item or kwargs.get("package") or "PackageA")
        item = item.strip() if isinstance(item, str) else "PackageA"
        start = (start or kwargs.get("start_location") or "Storage")
        start = start.strip() if isinstance(start, str) else "Storage"
        if item in ("PackageB", "Package_B"):
            pkg, dock = "Package_B", "Dock_2"
        else:
            pkg, dock = "Package_A", "Dock_1"
        start_map = {"Storage": "Storage", "Aisle": "Storage", "Dock": "Dock_1"}
        start_loc = start_map.get(start, "Storage")
        other = "Package_B" if pkg == "Package_A" else "Package_A"
        initial = [
            f"RobotAt({start_loc})",
            f"At({pkg}, Storage)",
            f"At({other}, Storage)",
            "RobotHandEmpty",
        ]
        goal = [f"At({pkg}, {dock})", "RobotAt(Charging_Bay)"]
        actions = get_warehouse_actions()
        title = f"Warehouse Dispatch * {pkg} -> {dock}"
    else:
        initial = ["On(A, B)", "OnTable(B)", "Clear(A)", "ArmEmpty"]
        goal = ["On(B, A)", "OnTable(A)", "Clear(B)"]
        actions = get_blocks_world_actions()
        title = "Classical Blocks World Inversion Planning"

    res = forward_state_space_planner(initial, goal, actions)
    res["problem_type"] = problem_type
    res["title"] = title
    res["initial_state"] = initial
    res["goal_state"] = goal
    res["user_inputs"] = {"item": item, "start": start}
    return res
