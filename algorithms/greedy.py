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


def greedy(grid: np.ndarray, start: tuple[int, int], goal: tuple[int, int]) -> dict:
    """Greedy Best-First Search using Manhattan distance heuristic."""
    t0 = time.perf_counter()

    if grid[start] == 1 or grid[goal] == 1:
        return {
            "algorithm": "Greedy Best-First Search",
            "found": False,
            "path": [],
            "explored": [],
            "explored_count": 0,
            "path_length": 0,
            "path_cost": 0,
            "execution_time_ms": (time.perf_counter() - t0) * 1000,
        }

    pq = [(manhattan_distance(start, goal), 0, start)]
    visited = {start}
    came_from = {}
    explored_order = []
    counter = 0

    while pq:
        _, _, current = heapq.heappop(pq)
        explored_order.append(current)

        if current == goal:
            path = reconstruct_path(came_from, start, goal)
            elapsed_ms = (time.perf_counter() - t0) * 1000
            return {
                "algorithm": "Greedy Best-First Search",
                "found": True,
                "path": path,
                "explored": explored_order,
                "explored_count": len(explored_order),
                "path_length": len(path),
                "path_cost": max(0, len(path) - 1),
                "execution_time_ms": elapsed_ms,
            }

        for neighbor in get_valid_neighbors(grid, current):
            if neighbor not in visited:
                visited.add(neighbor)
                came_from[neighbor] = current
                counter += 1
                h = manhattan_distance(neighbor, goal)
                heapq.heappush(pq, (h, counter, neighbor))

    elapsed_ms = (time.perf_counter() - t0) * 1000
    return {
        "algorithm": "Greedy Best-First Search",
        "found": False,
        "path": [],
        "explored": explored_order,
        "explored_count": len(explored_order),
        "path_length": 0,
        "path_cost": 0,
        "execution_time_ms": elapsed_ms,
    }
