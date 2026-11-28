"""Practical 9: plan warehouse robot actions with STRIPS-style state search."""
from collections import deque

START = ("A", "B", False)  # robot position, box position, carrying
GOAL = ("C", "C", False)
ADJACENT = {"A": ("B",), "B": ("A", "C"), "C": ("B",)}


def actions(state):
    robot, box, carrying = state
    out = []
    if carrying:
        for dest in ADJACENT[robot]:
            out.append((f"Move {robot}->{dest}", (dest, box, True)))
        out.append((f"Drop box at {robot}", (robot, robot, False)))
    else:
        for dest in ADJACENT[robot]:
            out.append((f"Move {robot}->{dest}", (dest, box, False)))
        if robot == box:
            out.append((f"Pick up box at {robot}", (robot, box, True)))
    return out


def plan(start, goal):
    queue, seen = deque([(start, [])]), {start}
    while queue:
        state, path = queue.popleft()
        if state == goal:
            return path
        for action, new_state in actions(state):
            if new_state not in seen:
                seen.add(new_state)
                queue.append((new_state, path + [action]))
    return None


def main():
    result = plan(START, GOAL)
    print("Warehouse robot plan: move the box from B to C.")
    for step, action in enumerate(result or [], 1):
        print(f"{step}. {action}")
    print("Goal reached:", result is not None)


if __name__ == "__main__":
    main()
