import heapq
import time
import numpy as np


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


def ucs(grid: np.ndarray, start: tuple[int, int], goal: tuple[int, int]) -> dict:
    """Uniform Cost Search (UCS) on a 2D grid."""
    t0 = time.perf_counter()

    if grid[start] == 1 or grid[goal] == 1:
        return {
            "algorithm": "Uniform Cost Search (UCS)",
            "found": False,
            "path": [],
            "explored": [],
            "explored_count": 0,
            "path_length": 0,
            "path_cost": 0,
            "execution_time_ms": (time.perf_counter() - t0) * 1000,
        }

    pq = [(0, 0, start)]  # (cost, tie_breaker, node)
    cost_so_far = {start: 0}
    came_from = {}
    explored_order = []
    visited = set()
    counter = 0

    while pq:
        current_cost, _, current = heapq.heappop(pq)

        if current in visited:
            continue
        visited.add(current)
        explored_order.append(current)

        if current == goal:
            path = reconstruct_path(came_from, start, goal)
            elapsed_ms = (time.perf_counter() - t0) * 1000
            return {
                "algorithm": "Uniform Cost Search (UCS)",
                "found": True,
                "path": path,
                "explored": explored_order,
                "explored_count": len(explored_order),
                "path_length": len(path),
                "path_cost": current_cost,
                "execution_time_ms": elapsed_ms,
            }

        for neighbor in get_valid_neighbors(grid, current):
            step_cost = 1
            new_cost = current_cost + step_cost
            if neighbor not in cost_so_far or new_cost < cost_so_far[neighbor]:
                cost_so_far[neighbor] = new_cost
                came_from[neighbor] = current
                counter += 1
                heapq.heappush(pq, (new_cost, counter, neighbor))

    elapsed_ms = (time.perf_counter() - t0) * 1000
    return {
        "algorithm": "Uniform Cost Search (UCS)",
        "found": False,
        "path": [],
        "explored": explored_order,
        "explored_count": len(explored_order),
        "path_length": 0,
        "path_cost": 0,
        "execution_time_ms": elapsed_ms,
    }
