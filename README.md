# RoboPath AI — Intelligent Robot Navigation and Path Planning Simulator

An interactive 2D warehouse robot navigation simulator built with **Python** and **Streamlit** that visualizes and benchmarks six foundational AI search algorithms across a 20×20 grid environment.

## Implemented Algorithms
1. **Breadth-First Search (BFS)** — Uninformed, level-order exploration; guarantees shortest unweighted path.
2. **Depth-First Search (DFS)** — Uninformed, deep branch exploration; low memory, non-optimal paths.
3. **Uniform Cost Search (UCS)** — Expands lowest cumulative path cost $g(n)$; guarantees optimal path.
4. **Greedy Best-First Search** — Heuristic-driven via Manhattan distance $h(n)$; fast but non-optimal.
5. **A* Search (A-Star)** — Combines $f(n) = g(n) + h(n)$; optimal and node-efficient.
6. **Iterative Deepening A* (IDA*)** — Memory-bounded iterative threshold search; optimal with linear space.

## Project Structure
```text
RoboPath_AI/
├── app.py
├── algorithms/
│   ├── __init__.py
│   ├── bfs.py
│   ├── dfs.py
│   ├── ucs.py
│   ├── greedy.py
│   ├── astar.py
│   └── idastar.py
├── modules/
│   ├── __init__.py
│   ├── grid.py
│   ├── visualization.py
│   ├── robot.py
│   └── comparison.py
├── assets/
│   └── robot.png
├── results/
│   └── comparison_results.csv
├── requirements.txt
└── README.md
```

## Quick Start
```bash
pip install -r requirements.txt
streamlit run app.py
```
