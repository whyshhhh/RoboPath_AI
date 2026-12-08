import random
import numpy as np


class GridEnvironment:
    """Manages the 20x20 warehouse navigation grid, obstacles, start, and goal."""

    def __init__(self, rows: int = 20, cols: int = 20):
        self.rows = rows
        self.cols = cols
        self.grid = np.zeros((rows, cols), dtype=int)  # 0 = free, 1 = obstacle
        self.start = (0, 0)
        self.goal = (rows - 1, cols - 1)

    def reset(self):
        """Clear all obstacles and restore default start and goal."""
        self.grid = np.zeros((self.rows, self.cols), dtype=int)
        self.start = (0, 0)
        self.goal = (self.rows - 1, self.cols - 1)

    def set_start(self, r: int, c: int) -> bool:
        if 0 <= r < self.rows and 0 <= c < self.cols and (r, c) != self.goal:
            self.grid[r, c] = 0
            self.start = (r, c)
            return True
        return False

    def set_goal(self, r: int, c: int) -> bool:
        if 0 <= r < self.rows and 0 <= c < self.cols and (r, c) != self.start:
            self.grid[r, c] = 0
            self.goal = (r, c)
            return True
        return False

    def toggle_obstacle(self, r: int, c: int):
        """Toggle a single cell between free and obstacle (excluding start/goal)."""
        if (r, c) == self.start or (r, c) == self.goal:
            return
        if 0 <= r < self.rows and 0 <= c < self.cols:
            self.grid[r, c] = 1 - self.grid[r, c]

    def set_obstacle(self, r: int, c: int, is_obstacle: bool = True):
        if (r, c) == self.start or (r, c) == self.goal:
            return
        if 0 <= r < self.rows and 0 <= c < self.cols:
            self.grid[r, c] = 1 if is_obstacle else 0

    def generate_random_obstacles(self, density: float = 0.25, seed: int | None = None):
        """Populate random obstacles according to density (0.0 to 0.6)."""
        if seed is not None:
            random.seed(seed)
            np.random.seed(seed)

        self.grid = np.zeros((self.rows, self.cols), dtype=int)
        for r in range(self.rows):
            for c in range(self.cols):
                if (r, c) in (self.start, self.goal):
                    continue
                if random.random() < density:
                    self.grid[r, c] = 1

    def generate_warehouse_preset(self):
        """Create structured warehouse aisle shelves with passages."""
        self.grid = np.zeros((self.rows, self.cols), dtype=int)
        self.start = (0, 0)
        self.goal = (self.rows - 1, self.cols - 1)

        shelf_cols = [3, 4, 8, 9, 13, 14, 17]
        for c in shelf_cols:
            for r in range(2, self.rows - 2):
                # Leave cross-aisles at rows 6, 12, 13
                if r not in (6, 12, 13):
                    self.grid[r, c] = 1

        self.grid[self.start] = 0
        self.grid[self.goal] = 0

    def generate_unsolvable_trap(self):
        """Create a walled enclosure around the goal to test no-path handling."""
        self.reset()
        gr, gc = self.goal
        for dr in [-2, -1, 0]:
            for dc in [-2, -1, 0]:
                nr, nc = gr + dr, gc + dc
                if 0 <= nr < self.rows and 0 <= nc < self.cols and (nr, nc) != self.goal:
                    if dr == -2 or dc == -2:
                        self.grid[nr, nc] = 1
