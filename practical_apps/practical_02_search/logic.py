"""Practical 2: compare BFS, DFS and uniform-cost search on a campus map."""
from collections import deque
import heapq

CAMPUS = {
    "Hostel": [("Canteen", 2), ("MainBldg", 4)],
    "Canteen": [("Hostel", 2), ("Library", 3), ("Garden", 5)],
    "Library": [("Canteen", 3), ("ExamHall", 2), ("Garden", 2)],
    "MainBldg": [("Hostel", 4), ("Garden", 3)],
    "Garden": [("Canteen", 5), ("MainBldg", 3), ("Library", 2), ("ExamHall", 4)],
    "ExamHall": [("Library", 2), ("Garden", 4)],
}


def rebuild(parent, goal):
    path = [goal]
    while path[-1] in parent:
        path.append(parent[path[-1]])
    return list(reversed(path))


def bfs(graph, start, goal):
    queue, seen, parent = deque([start]), {start}, {}
    expanded = 0
    while queue:
        node = queue.popleft()
        expanded += 1
        if node == goal:
            return rebuild(parent, goal), expanded
        for nxt, _ in graph[node]:
            if nxt not in seen:
                seen.add(nxt)
                parent[nxt] = node
                queue.append(nxt)
    return None, expanded


def dfs(graph, start, goal):
    stack, seen, parent = [start], {start}, {}
    expanded = 0
    while stack:
        node = stack.pop()
        expanded += 1
        if node == goal:
            return rebuild(parent, goal), expanded
        for nxt, _ in graph[node]:
            if nxt not in seen:
                seen.add(nxt)
                parent[nxt] = node
                stack.append(nxt)
    return None, expanded


def ucs(graph, start, goal):
    heap, best, parent, done = [(0, start)], {start: 0}, {}, set()
    expanded = 0
    while heap:
        cost, node = heapq.heappop(heap)
        if node in done:
            continue
        done.add(node)
        expanded += 1
        if node == goal:
            return rebuild(parent, goal), cost, expanded
        for nxt, minutes in graph[node]:
            new_cost = cost + minutes
            if new_cost < best.get(nxt, float("inf")):
                best[nxt], parent[nxt] = new_cost, node
                heapq.heappush(heap, (new_cost, nxt))
    return None, None, expanded


def main():
    start, goal = "Hostel", "ExamHall"
    print(f"Campus route: {start} -> {goal}")
    path, expanded = bfs(CAMPUS, start, goal)
    print(f"BFS (fewest edges): {' -> '.join(path)} | edges={len(path)-1} | expanded={expanded}")
    path, expanded = dfs(CAMPUS, start, goal)
    print(f"DFS:               {' -> '.join(path)} | expanded={expanded}")
    path, cost, expanded = ucs(CAMPUS, start, goal)
    print(f"UCS (least time):  {' -> '.join(path)} | minutes={cost} | expanded={expanded}")


if __name__ == "__main__":
    main()
