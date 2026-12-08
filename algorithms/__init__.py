from .bfs import bfs
from .dfs import dfs
from .ucs import ucs
from .greedy import greedy
from .astar import astar
from .idastar import idastar

ALGORITHMS = {
    "Breadth-First Search (BFS)": bfs,
    "Depth-First Search (DFS)": dfs,
    "Uniform Cost Search (UCS)": ucs,
    "Greedy Best-First Search": greedy,
    "A* Search (A-Star)": astar,
    "Iterative Deepening A* (IDA*)": idastar,
}

ALGORITHM_DESCRIPTIONS = {
    "Breadth-First Search (BFS)": {
        "type": "Uninformed Search",
        "complete": "Yes",
        "optimal": "Yes (for unweighted grids)",
        "time_complexity": "O(V + E)",
        "space_complexity": "O(V)",
        "description": "Explores the grid level-by-level outward from the start node using a FIFO queue. Guarantees the shortest path in terms of steps on a uniform-cost 4-directional grid, though it explores broadly in all directions.",
    },
    "Depth-First Search (DFS)": {
        "type": "Uninformed Search",
        "complete": "Yes (on finite grids with visited tracking)",
        "optimal": "No",
        "time_complexity": "O(V + E)",
        "space_complexity": "O(V)",
        "description": "Explores as deeply as possible along each branch using a LIFO stack before backtracking. Fast in memory and occasionally lucky, but often produces winding, suboptimal paths.",
    },
    "Uniform Cost Search (UCS)": {
        "type": "Uninformed Search",
        "complete": "Yes",
        "optimal": "Yes",
        "time_complexity": "O(E + V log V)",
        "space_complexity": "O(V)",
        "description": "Expands the node with the lowest cumulative path cost g(n) using a priority queue. Equivalent to Dijkstra's algorithm on grids and guarantees the minimum-cost path.",
    },
    "Greedy Best-First Search": {
        "type": "Informed Search (Heuristic)",
        "complete": "Yes (with visited tracking)",
        "optimal": "No",
        "time_complexity": "O(E + V log V)",
        "space_complexity": "O(V)",
        "description": "Selects the node closest to the goal based solely on the Manhattan distance heuristic h(n). Very fast in open spaces, but can get trapped by U-shaped obstacles and does not guarantee the shortest path.",
    },
    "A* Search (A-Star)": {
        "type": "Informed Search (Heuristic)",
        "complete": "Yes",
        "optimal": "Yes (admissible heuristic)",
        "time_complexity": "O(E + V log V)",
        "space_complexity": "O(V)",
        "description": "Combines actual path cost g(n) and Manhattan distance heuristic h(n) via f(n) = g(n) + h(n). Balances speed and optimality, making it the gold standard for 2D grid pathfinding.",
    },
    "Iterative Deepening A* (IDA*)": {
        "type": "Informed Search (Memory-Bounded)",
        "complete": "Yes",
        "optimal": "Yes (admissible heuristic)",
        "time_complexity": "O(b^d)",
        "space_complexity": "O(d)",
        "description": "Performs depth-first searches bounded by an f(n) = g(n) + h(n) threshold that increases iteratively. Achieves A* optimality while using linear memory proportional to path depth.",
    },
}
