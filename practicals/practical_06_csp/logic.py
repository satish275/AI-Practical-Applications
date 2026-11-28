"""
Practical 6: Constraint Satisfaction Problems
Primary: AI Exam Timetable Generator (Backtracking + Consistency Checking)
Also: Australia Map Coloring and N-Queens (legacy / comparison)
"""

import time

# =============================================================================
# EXAM TIMETABLE CSP
# =============================================================================

DEFAULT_SUBJECTS = [
    {"name": "Artificial Intelligence", "code": "AI", "students": 55, "duration": "3 Hours", "group": "BCA Sem 5"},
    {"name": "Machine Learning", "code": "ML", "students": 50, "duration": "3 Hours", "group": "BCA Sem 5"},
    {"name": "Database Management", "code": "DBMS", "students": 45, "duration": "3 Hours", "group": "MCA Sem 5"},
    {"name": "Computer Networks", "code": "CN", "students": 40, "duration": "3 Hours", "group": "B.Tech Sem 5"},
    {"name": "Python Programming", "code": "Python", "students": 35, "duration": "3 Hours", "group": "MCA Sem 5"},
    {"name": "Data Science", "code": "DS", "students": 30, "duration": "3 Hours", "group": "B.Tech Sem 5"},
]

DEFAULT_ROOMS = [
    {"name": "Room A", "capacity": 60},
    {"name": "Room B", "capacity": 40},
    {"name": "Room C", "capacity": 30},
]

DEFAULT_SLOTS = [
    {"day": "Monday", "time": "09:00-12:00", "period": "Morning"},
    {"day": "Monday", "time": "02:00-05:00", "period": "Afternoon"},
    {"day": "Tuesday", "time": "09:00-12:00", "period": "Morning"},
    {"day": "Tuesday", "time": "02:00-05:00", "period": "Afternoon"},
    {"day": "Wednesday", "time": "09:00-12:00", "period": "Morning"},
    {"day": "Wednesday", "time": "02:00-05:00", "period": "Afternoon"},
]


def _slot_key(slot):
    return f"{slot['day']}|{slot['time']}"


def _value_key(slot, room):
    return f"{slot['day']}|{slot['time']}|{room['name']}"


def _parse_value(value):
    day, time_str, room = value.split("|")
    return {"day": day, "time": time_str, "room": room}


def is_consistent_timetable(var, value, assignment, subjects_by_code, rooms_by_name, max_exams_per_day=2):
    """
    Consistency checking for exam timetable CSP.
    Returns (ok: bool, reason: str)
    """
    subj = subjects_by_code[var]
    val = _parse_value(value)
    room = rooms_by_name[val["room"]]

    # Capacity
    if subj["students"] > room["capacity"]:
        return False, (
            f"Room capacity: {subj['name']} has {subj['students']} students but "
            f"{room['name']} holds only {room['capacity']}."
        )

    # Same subject only once (implicit -- variables assigned once)
    # Room conflict + student group conflict + max exams/day
    group_day_count = 0
    for other_var, other_val in assignment.items():
        if other_var == var:
            continue
        ov = _parse_value(other_val)
        other = subjects_by_code[other_var]

        # Room conflict: same room + same day/time
        if ov["day"] == val["day"] and ov["time"] == val["time"] and ov["room"] == val["room"]:
            return False, (
                f"Room conflict: {other['name']} already uses {val['room']} on "
                f"{val['day']} {val['time']}."
            )

        # Student group conflict: same group cannot have two exams same slot
        if other["group"] == subj["group"] and ov["day"] == val["day"] and ov["time"] == val["time"]:
            return False, (
                f"Student conflict: Group {subj['group']} already has {other['name']} at "
                f"{val['day']} {val['time']}."
            )

        # Max exams per day for same student group
        if other["group"] == subj["group"] and ov["day"] == val["day"]:
            group_day_count += 1

    if group_day_count >= max_exams_per_day:
        return False, (
            f"Max exams/day: Group {subj['group']} already has {group_day_count} exam(s) on "
            f"{val['day']} (limit {max_exams_per_day})."
        )

    # Break constraint: morning + afternoon same day is allowed (gap exists).
    # Reject would only apply if we had overlapping slots -- our slots don't overlap.
    return True, "Consistent"


def generate_exam_timetable(payload=None):
    """
    Backtracking CSP solver for university exam timetable.
    Accepts user inputs: max_exams_per_day, num_subjects, num_rooms, num_slots.
    """
    payload = payload or {}
    subjects = payload.get("subjects")
    rooms = payload.get("rooms")
    slots = payload.get("slots")
    max_exams_per_day = int(payload.get("max_exams_per_day", 2))

    if not subjects:
        n_subj = int(payload.get("num_subjects", payload.get("nsubj", 6)) or 6)
        n_subj = max(3, min(n_subj, len(DEFAULT_SUBJECTS)))
        subjects = DEFAULT_SUBJECTS[:n_subj]
    if not rooms:
        n_rooms = int(payload.get("num_rooms", payload.get("nrooms", 3)) or 3)
        n_rooms = max(2, min(n_rooms, len(DEFAULT_ROOMS)))
        rooms = DEFAULT_ROOMS[:n_rooms]
    if not slots:
        n_slots = int(payload.get("num_slots", payload.get("nslots", 6)) or 6)
        n_slots = max(2, min(n_slots, len(DEFAULT_SLOTS)))
        # Prefer whole days (2 slots/day)
        if n_slots % 2 == 1:
            n_slots += 1
        slots = DEFAULT_SLOTS[:n_slots]

    # Normalize
    subjects = [
        {
            "name": s.get("name", s.get("code", "Subject")),
            "code": s.get("code") or s.get("name", "S")[:8].replace(" ", ""),
            "students": int(s.get("students", 30)),
            "duration": s.get("duration", "3 Hours"),
            "group": s.get("group", "General"),
        }
        for s in subjects
    ]
    rooms = [{"name": r["name"], "capacity": int(r["capacity"])} for r in rooms]
    slots = [{"day": s["day"], "time": s["time"], "period": s.get("period", "")} for s in slots]

    subjects_by_code = {s["code"]: s for s in subjects}
    rooms_by_name = {r["name"]: r for r in rooms}
    variables = [s["code"] for s in subjects]

    # Domain: Date + Time Slot + Room (only rooms that fit capacity)
    domains = {}
    for s in subjects:
        dom = []
        for slot in slots:
            for room in rooms:
                if s["students"] <= room["capacity"]:
                    dom.append(_value_key(slot, room))
        domains[s["code"]] = dom

    domain_size = sum(len(d) for d in domains.values())
    start_time = time.perf_counter()
    assignment = {}
    stats = {
        "assignments_tried": 0,
        "backtracks": 0,
        "constraint_checks": 0,
        "variables": len(variables),
        "domain_values": domain_size,
    }
    trace = []

    def select_unassigned():
        """Fixed syllabus order (AI, ML, ...) so students see conflicts clearly."""
        for v in variables:
            if v not in assignment:
                return v
        return None

    def backtrack():
        var = select_unassigned()
        if var is None:
            return True

        for value in list(domains[var]):
            stats["assignments_tried"] += 1
            stats["constraint_checks"] += 1
            ok, reason = is_consistent_timetable(
                var, value, assignment, subjects_by_code, rooms_by_name, max_exams_per_day
            )
            pretty = value.replace("|", " / ")
            subj_name = subjects_by_code[var]["name"]
            short_code = var

            if ok:
                assignment[var] = value
                trace.append({
                    "step": len(trace) + 1,
                    "action": "ASSIGN",
                    "variable": var,
                    "subject": subj_name,
                    "value": pretty,
                    "ok": True,
                    "note": f"Assign {short_code} -> {pretty}",
                    "reason": "Consistent -- no constraint violated.",
                })
                if backtrack():
                    return True
                # Backtrack
                stats["backtracks"] += 1
                trace.append({
                    "step": len(trace) + 1,
                    "action": "BACKTRACK",
                    "variable": var,
                    "subject": subj_name,
                    "value": pretty,
                    "ok": False,
                    "note": f"Backtracking from {short_code} -> {pretty}",
                    "reason": "Conflict found later -- undo this assignment and try next value.",
                })
                del assignment[var]
            else:
                stats["constraint_checks"] += 1
                # Log every rejection so the UI can teach consistency checking
                if len(trace) < 120:
                    trace.append({
                        "step": len(trace) + 1,
                        "action": "REJECT",
                        "variable": var,
                        "subject": subj_name,
                        "value": pretty,
                        "ok": False,
                        "note": f"Try {short_code} -> {pretty}",
                        "reason": reason,
                    })
        return False

    success = backtrack()
    exec_ms = round((time.perf_counter() - start_time) * 1000, 3)

    timetable = []
    if success:
        for code, value in assignment.items():
            parsed = _parse_value(value)
            subj = subjects_by_code[code]
            timetable.append({
                "subject": subj["name"],
                "code": code,
                "day": parsed["day"],
                "time": parsed["time"],
                "room": parsed["room"],
                "students": subj["students"],
                "group": subj["group"],
                "duration": subj["duration"],
            })
        # Sort by day order then time
        day_order = {"Monday": 0, "Tuesday": 1, "Wednesday": 2, "Thursday": 3, "Friday": 4}
        timetable.sort(key=lambda r: (day_order.get(r["day"], 9), r["time"], r["room"]))

    groups = sorted({s["group"] for s in subjects})

    return {
        "problem": "exam_timetable",
        "title": "AI Exam Timetable Generator",
        "success": success,
        "solution": assignment if success else {},
        "timetable": timetable,
        "subjects": subjects,
        "rooms": rooms,
        "slots": slots,
        "groups": groups,
        "setup": {
            "num_subjects": len(subjects),
            "num_rooms": len(rooms),
            "num_slots": len(slots),
            "max_exams_per_day": max_exams_per_day,
        },
        "stats": {
            "variables": stats["variables"],
            "domains": stats["domain_values"],
            "assignments_tried": stats["assignments_tried"],
            "backtracks": stats["backtracks"],
            "constraint_checks": stats["constraint_checks"],
            "solution_found": success,
        },
        # Flat aliases for older UI bits
        "backtracks": stats["backtracks"],
        "assignments": stats["assignments_tried"],
        "execution_time_ms": exec_ms,
        "steps": trace[:80],
        "constraints_satisfied": success,
        "message": "ALL CONSTRAINTS SATISFIED" if success else "No feasible timetable under current constraints",
    }


# =============================================================================
# LEGACY: Map Coloring & N-Queens
# =============================================================================

AUSTRALIA_REGIONS = ["WA", "NT", "SA", "Q", "NSW", "V", "T"]
AUSTRALIA_ADJACENCY = {
    "WA": ["NT", "SA"],
    "NT": ["WA", "SA", "Q"],
    "SA": ["WA", "NT", "Q", "NSW", "V"],
    "Q": ["NT", "SA", "NSW"],
    "NSW": ["Q", "SA", "V"],
    "V": ["SA", "NSW"],
    "T": [],
}
REGION_COORDINATES = {
    "WA": {"x": 100, "y": 180, "name": "Western Australia"},
    "NT": {"x": 260, "y": 100, "name": "Northern Territory"},
    "SA": {"x": 250, "y": 250, "name": "South Australia"},
    "Q": {"x": 420, "y": 120, "name": "Queensland"},
    "NSW": {"x": 430, "y": 250, "name": "New South Wales"},
    "V": {"x": 390, "y": 340, "name": "Victoria"},
    "T": {"x": 430, "y": 420, "name": "Tasmania"},
}
COLOR_NAMES = ["Red", "Green", "Blue", "Yellow"]


def is_consistent_map(var, color, assignment, adjacency):
    for neighbor in adjacency.get(var, []):
        if neighbor in assignment and assignment[neighbor] == color:
            return False
    return True


def solve_map_coloring(num_colors=3, use_mrv=True):
    start_time = time.perf_counter()
    colors = COLOR_NAMES[:num_colors]
    adjacency = AUSTRALIA_ADJACENCY
    variables = list(AUSTRALIA_REGIONS)
    domains = {v: list(colors) for v in variables}
    assignment = {}
    stats = {"backtracks": 0, "assignments": 0}
    trace = []

    def select_unassigned_variable():
        unassigned = [v for v in variables if v not in assignment]
        if not unassigned:
            return None
        if not use_mrv:
            return unassigned[0]
        return min(unassigned, key=lambda var: len(domains[var]))

    def backtrack():
        var = select_unassigned_variable()
        if var is None:
            return True
        for color in list(domains[var]):
            stats["assignments"] += 1
            if is_consistent_map(var, color, assignment, adjacency):
                assignment[var] = color
                trace.append({
                    "step": len(trace) + 1, "action": "ASSIGN", "variable": var,
                    "color": color, "note": f"Assign {color} to {var}",
                })
                removed = {}
                consistent = True
                for neighbor in adjacency.get(var, []):
                    if neighbor not in assignment and color in domains[neighbor]:
                        removed.setdefault(neighbor, []).append(color)
                        domains[neighbor].remove(color)
                        if not domains[neighbor]:
                            consistent = False
                if consistent and backtrack():
                    return True
                stats["backtracks"] += 1
                trace.append({
                    "step": len(trace) + 1, "action": "BACKTRACK", "variable": var,
                    "color": color, "note": f"Backtrack from {var} ({color})",
                })
                del assignment[var]
                for n, cols in removed.items():
                    domains[n].extend(cols)
        return False

    success = backtrack()
    return {
        "problem": "map_coloring",
        "num_colors": num_colors,
        "colors": colors,
        "success": success,
        "solution": assignment if success else {},
        "backtracks": stats["backtracks"],
        "assignments": stats["assignments"],
        "execution_time_ms": round((time.perf_counter() - start_time) * 1000, 3),
        "regions": REGION_COORDINATES,
        "adjacency": adjacency,
        "steps": trace[:35],
    }


def solve_n_queens(n=4):
    start_time = time.perf_counter()
    board = [-1] * n
    stats = {"backtracks": 0, "assignments": 0}
    trace = []

    def is_safe(row, col):
        for r in range(row):
            c = board[r]
            if c == col or abs(c - col) == abs(r - row):
                return False
        return True

    def backtrack_queens(row):
        if row == n:
            return True
        for col in range(n):
            stats["assignments"] += 1
            if is_safe(row, col):
                board[row] = col
                trace.append({
                    "step": len(trace) + 1, "action": "PLACE", "row": row, "col": col,
                    "note": f"Place Queen at ({row},{col})",
                })
                if backtrack_queens(row + 1):
                    return True
                stats["backtracks"] += 1
                trace.append({
                    "step": len(trace) + 1, "action": "BACKTRACK", "row": row, "col": col,
                    "note": f"Backtrack row {row}",
                })
                board[row] = -1
        return False

    success = backtrack_queens(0)
    return {
        "problem": "n_queens",
        "n": n,
        "success": success,
        "solution": board if success else [],
        "backtracks": stats["backtracks"],
        "assignments": stats["assignments"],
        "execution_time_ms": round((time.perf_counter() - start_time) * 1000, 3),
        "steps": trace[:35],
    }
