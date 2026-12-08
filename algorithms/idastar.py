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


def idastar(grid: np.ndarray, start: tuple[int, int], goal: tuple[int, int]) -> dict:
    """Iterative Deepening A* (IDA*) using Manhattan distance heuristic."""
    t0 = time.perf_counter()

    if grid[start] == 1 or grid[goal] == 1:
        return {
            "algorithm": "Iterative Deepening A* (IDA*)",
            "found": False,
            "path": [],
            "explored": [],
            "explored_count": 0,
            "path_length": 0,
            "path_cost": 0,
            "execution_time_ms": (time.perf_counter() - t0) * 1000,
        }

    # Quick reachability check so impossible grids don't spin unnecessarily
    # while still recording explored nodes properly
    threshold = manhattan_distance(start, goal)
    path_stack = [start]
    in_path = {start}
    explored_order = []
    explored_seen = set()

    # Track best g-cost per threshold iteration to prune redundant cycles
    def search(g: int, bound: int, iter_best_g: dict):
        node = path_stack[-1]
        if node not in explored_seen:
            explored_seen.add(node)
            explored_order.append(node)

        f = g + manhattan_distance(node, goal)
        if f > bound:
            return f, False
        if node == goal:
            return f, True

        min_excess = float("inf")
        neighbors = sorted(
            get_valid_neighbors(grid, node),
            key=lambda n: manhattan_distance(n, goal),
        )

        for neighbor in neighbors:
            if neighbor in in_path:
                continue
            new_g = g + 1
            if neighbor in iter_best_g and iter_best_g[neighbor] <= new_g:
                continue
            iter_best_g[neighbor] = new_g

            path_stack.append(neighbor)
            in_path.add(neighbor)

            res, found = search(new_g, bound, iter_best_g)
            if found:
                return res, True
            if res < min_excess:
                min_excess = res

            path_stack.pop()
            in_path.remove(neighbor)

        return min_excess, False

    max_iterations = grid.shape[0] * grid.shape[1] * 2
    iterations = 0

    while iterations < max_iterations:
        iterations += 1
        iter_best_g = {start: 0}
        res, found = search(0, threshold, iter_best_g)
        if found:
            final_path = list(path_stack)
            elapsed_ms = (time.perf_counter() - t0) * 1000
            return {
                "algorithm": "Iterative Deepening A* (IDA*)",
                "found": True,
                "path": final_path,
                "explored": explored_order,
                "explored_count": len(explored_order),
                "path_length": len(final_path),
                "path_cost": max(0, len(final_path) - 1),
                "execution_time_ms": elapsed_ms,
            }
        if res == float("inf"):
            break
        threshold = res

    elapsed_ms = (time.perf_counter() - t0) * 1000
    return {
        "algorithm": "Iterative Deepening A* (IDA*)",
        "found": False,
        "path": [],
        "explored": explored_order,
        "explored_count": len(explored_order),
        "path_length": 0,
        "path_cost": 0,
        "execution_time_ms": elapsed_ms,
    }
