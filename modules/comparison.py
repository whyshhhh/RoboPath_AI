import os
import pandas as pd
import numpy as np
from algorithms import ALGORITHMS


def run_all_algorithms(grid: np.ndarray, start: tuple[int, int], goal: tuple[int, int]) -> tuple[pd.DataFrame, dict]:
    """Execute all 6 pathfinding algorithms on the same grid and collect metrics."""
    rows = []
    raw_results = {}

    for name, algo_fn in ALGORITHMS.items():
        res = algo_fn(grid, start, goal)
        raw_results[name] = res
        rows.append(
            {
                "Algorithm": name,
                "Path Found": "Yes" if res["found"] else "No",
                "Explored Nodes": res["explored_count"],
                "Path Length (Cells)": res["path_length"],
                "Path Cost": res["path_cost"],
                "Execution Time (ms)": round(res["execution_time_ms"], 4),
            }
        )

    df = pd.DataFrame(rows)
    return df, raw_results


def save_results_csv(df: pd.DataFrame, filepath: str = "results/comparison_results.csv"):
    """Persist benchmark results to CSV."""
    os.makedirs(os.path.dirname(filepath), exist_ok=True)
    df.to_csv(filepath, index=False)


def load_results_csv(filepath: str = "results/comparison_results.csv") -> pd.DataFrame:
    """Load saved benchmark results if available."""
    if os.path.exists(filepath):
        return pd.read_csv(filepath)
    return pd.DataFrame()
