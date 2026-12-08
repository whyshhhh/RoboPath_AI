import time
import numpy as np


def get_valid_neighbors(grid: np.ndarray, pos: tuple[int, int]) -> list[tuple[int, int]]:
    """Return valid 4-directional neighbors avoiding obstacles."""
    rows, cols = grid.shape
    r, c = pos
    # Reverse order so Up/Right are popped first from stack
    directions = [(0, -1), (1, 0), (0, 1), (-1, 0)]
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


def dfs(grid: np.ndarray, start: tuple[int, int], goal: tuple[int, int]) -> dict:
    """Depth-First Search (DFS) on a 2D grid."""
    t0 = time.perf_counter()

    if grid[start] == 1 or grid[goal] == 1:
        return {
            "algorithm": "Depth-First Search (DFS)",
            "found": False,
            "path": [],
            "explored": [],
            "explored_count": 0,
            "path_length": 0,
            "path_cost": 0,
            "execution_time_ms": (time.perf_counter() - t0) * 1000,
        }

    stack = [start]
    visited = set()
    came_from = {}
    explored_order = []

    while stack:
        current = stack.pop()
        if current in visited:
            continue

        visited.add(current)
        explored_order.append(current)

        if current == goal:
            path = reconstruct_path(came_from, start, goal)
            elapsed_ms = (time.perf_counter() - t0) * 1000
            return {
                "algorithm": "Depth-First Search (DFS)",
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
                if neighbor not in came_from:
                    came_from[neighbor] = current
                stack.append(neighbor)

    elapsed_ms = (time.perf_counter() - t0) * 1000
    return {
        "algorithm": "Depth-First Search (DFS)",
        "found": False,
        "path": [],
        "explored": explored_order,
        "explored_count": len(explored_order),
        "path_length": 0,
        "path_cost": 0,
        "execution_time_ms": elapsed_ms,
    }
