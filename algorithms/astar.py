import heapq
import time
import numpy as np


def manhattan_distance(a: tuple[int, int], b: tuple[int, int]) -> int:
    return abs(a[0] - b[0]) + abs(a[1] - b[1])


def get_valid_neighbors(grid: np.ndarray, pos: tuple[int, int]) -> list[tuple[int, int]]:
    rows, cols = grid.shape
    r, c = pos
    directions = [(-1, 0), (0, 1), (1, 0), (0, -1)]
    neighbors = []
    for dr, dc in directions:
        nr, nc = r + dr, c + dc
        if 0 <= nr < rows and 0 <= nc < cols and grid[nr, nc] != 1:
            neighbors.append((nr, nc))
    return neighbors


def reconstruct_path(came_from: dict, start: tuple[int, int], goal: tuple[int, int]) -> list[tuple[int, int]]:
    if goal not in came_from and goal != start:
        return []
    path = [goal]
    curr = goal
    while curr != start:
        curr = came_from[curr]
        path.append(curr)
    path.reverse()
    return path


def astar(grid: np.ndarray, start: tuple[int, int], goal: tuple[int, int]) -> dict:
    """A* Search using f(n) = g(n) + h(n) with Manhattan distance."""
    t0 = time.perf_counter()

    if grid[start] == 1 or grid[goal] == 1:
        return {
            "algorithm": "A* Search (A-Star)",
            "found": False,
            "path": [],
            "explored": [],
            "explored_count": 0,
            "path_length": 0,
            "path_cost": 0,
            "execution_time_ms": (time.perf_counter() - t0) * 1000,
        }

    h_start = manhattan_distance(start, goal)
    pq = [(h_start, h_start, 0, start)]  # (f_score, h_score, tie_breaker, node)
    g_score = {start: 0}
    came_from = {}
    explored_order = []
    closed_set = set()
    counter = 0

    while pq:
        _, _, _, current = heapq.heappop(pq)

        if current in closed_set:
            continue
        closed_set.add(current)
        explored_order.append(current)

        if current == goal:
            path = reconstruct_path(came_from, start, goal)
            elapsed_ms = (time.perf_counter() - t0) * 1000
            return {
                "algorithm": "A* Search (A-Star)",
                "found": True,
                "path": path,
                "explored": explored_order,
                "explored_count": len(explored_order),
                "path_length": len(path),
                "path_cost": g_score[goal],
                "execution_time_ms": elapsed_ms,
            }

        for neighbor in get_valid_neighbors(grid, current):
            tentative_g = g_score[current] + 1
            if neighbor not in g_score or tentative_g < g_score[neighbor]:
                came_from[neighbor] = current
                g_score[neighbor] = tentative_g
                h = manhattan_distance(neighbor, goal)
                f = tentative_g + h
                counter += 1
                heapq.heappush(pq, (f, h, counter, neighbor))

    elapsed_ms = (time.perf_counter() - t0) * 1000
    return {
        "algorithm": "A* Search (A-Star)",
        "found": False,
        "path": [],
        "explored": explored_order,
        "explored_count": len(explored_order),
        "path_length": 0,
        "path_cost": 0,
        "execution_time_ms": elapsed_ms,
    }
