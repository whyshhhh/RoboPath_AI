import os
import matplotlib.pyplot as plt
import matplotlib.patches as patches
from matplotlib.offsetbox import OffsetImage, AnnotationBbox
import numpy as np
import pandas as pd


def render_grid_figure(
    grid: np.ndarray,
    start: tuple[int, int],
    goal: tuple[int, int],
    explored: list[tuple[int, int]] | None = None,
    path: list[tuple[int, int]] | None = None,
    robot_pos: tuple[int, int] | None = None,
    robot_icon_path: str = "assets/robot.png",
    title: str = "RoboPath AI — 20x20 Warehouse Grid",
):
    """Render the 20x20 grid, explored nodes, path, and optional robot sprite."""
    rows, cols = grid.shape
    explored_set = set(explored) if explored else set()
    path_set = set(path) if path else set()

    fig, ax = plt.subplots(figsize=(7.2, 7.2), dpi=120)
    fig.patch.set_facecolor("#0E1117")
    ax.set_facecolor("#161B22")

    for r in range(rows):
        for c in range(cols):
            cell = (r, c)
            if grid[r, c] == 1:
                color = "#30363D"  # Obstacle wall/shelf
            elif cell == start:
                color = "#2EA043"  # Start green
            elif cell == goal:
                color = "#DA3633"  # Goal red
            elif cell in path_set:
                color = "#F2CC60"  # Optimal/final path gold
            elif cell in explored_set:
                color = "#1F6FEB"  # Explored node blue
            else:
                color = "#161B22"  # Free floor

            rect = patches.Rectangle(
                (c, rows - 1 - r),
                1,
                1,
                linewidth=0.6,
                edgecolor="#262C36",
                facecolor=color,
            )
            ax.add_patch(rect)

    # Draw smooth path line overlay if path exists
    if path and len(path) > 1:
        xs = [c + 0.5 for (_, c) in path]
        ys = [rows - 1 - r + 0.5 for (r, _) in path]
        ax.plot(xs, ys, color="#FFF8C5", linewidth=2.2, alpha=0.9, zorder=4)

    # Start and Goal markers
    ax.text(
        start[1] + 0.5,
        rows - 1 - start[0] + 0.5,
        "S",
        color="white",
        ha="center",
        va="center",
        fontsize=9,
        fontweight="bold",
        zorder=5,
    )
    ax.text(
        goal[1] + 0.5,
        rows - 1 - goal[0] + 0.5,
        "G",
        color="white",
        ha="center",
        va="center",
        fontsize=9,
        fontweight="bold",
        zorder=5,
    )

    # Robot sprite or marker
    if robot_pos is not None:
        rx = robot_pos[1] + 0.5
        ry = rows - 1 - robot_pos[0] + 0.5
        if os.path.exists(robot_icon_path):
            img = plt.imread(robot_icon_path)
            imagebox = OffsetImage(img, zoom=0.36)
            ab = AnnotationBbox(imagebox, (rx, ry), frameon=False, zorder=6)
            ax.add_artist(ab)
        else:
            ax.scatter([rx], [ry], s=180, color="#00E5FF", edgecolors="black", zorder=6)

    ax.set_xlim(0, cols)
    ax.set_ylim(0, rows)
    ax.set_xticks(np.arange(0.5, cols, 1))
    ax.set_yticks(np.arange(0.5, rows, 1))
    ax.set_xticklabels([str(i) for i in range(cols)], fontsize=7, color="#8B949E")
    ax.set_yticklabels([str(i) for i in range(rows - 1, -1, -1)], fontsize=7, color="#8B949E")
    ax.tick_params(length=0)
    ax.set_title(title, color="#F0F6FC", fontsize=12, fontweight="bold", pad=12)

    # Legend
    legend_items = [
        patches.Patch(color="#2EA043", label="Start (S)"),
        patches.Patch(color="#DA3633", label="Goal (G)"),
        patches.Patch(color="#30363D", label="Obstacle"),
        patches.Patch(color="#1F6FEB", label="Explored"),
        patches.Patch(color="#F2CC60", label="Final Path"),
    ]
    ax.legend(
        handles=legend_items,
        loc="upper center",
        bbox_to_anchor=(0.5, -0.04),
        ncol=5,
        frameon=False,
        fontsize=8,
        labelcolor="#C9D1D9",
    )

    plt.tight_layout()
    return fig


def render_comparison_charts(df: pd.DataFrame):
    """Generate multi-panel performance comparison charts across algorithms."""
    fig, axes = plt.subplots(1, 3, figsize=(15, 4.6), dpi=120)
    fig.patch.set_facecolor("#0E1117")

    short_names = [
        name.replace("Breadth-First Search (BFS)", "BFS")
        .replace("Depth-First Search (DFS)", "DFS")
        .replace("Uniform Cost Search (UCS)", "UCS")
        .replace("Greedy Best-First Search", "Greedy")
        .replace("A* Search (A-Star)", "A*")
        .replace("Iterative Deepening A* (IDA*)", "IDA*")
        for name in df["Algorithm"]
    ]

    palette = ["#58A6FF", "#BC8CFF", "#3FB950", "#D29922", "#F78166", "#79C0FF"]

    metrics = [
        ("Explored Nodes", "Nodes Explored (Lower = More Efficient)", "Nodes"),
        ("Path Cost", "Path Cost / Steps (Lower = Shorter Path)", "Steps"),
        ("Execution Time (ms)", "Execution Time (ms)", "Milliseconds"),
    ]

    for ax, (col, title, ylabel) in zip(axes, metrics):
        ax.set_facecolor("#161B22")
        bars = ax.bar(short_names, df[col], color=palette[: len(short_names)], edgecolor="#30363D")
        ax.set_title(title, color="#F0F6FC", fontsize=10, fontweight="bold", pad=10)
        ax.set_ylabel(ylabel, color="#8B949E", fontsize=9)
        ax.tick_params(axis="x", colors="#C9D1D9", labelsize=9)
        ax.tick_params(axis="y", colors="#8B949E", labelsize=8)
        ax.spines["top"].set_visible(False)
        ax.spines["right"].set_visible(False)
        ax.spines["left"].set_color("#30363D")
        ax.spines["bottom"].set_color("#30363D")
        ax.grid(axis="y", linestyle="--", alpha=0.2, color="#8B949E")

        for bar in bars:
            val = bar.get_height()
            label = f"{val:.2f}" if col == "Execution Time (ms)" else f"{int(val)}"
            ax.text(
                bar.get_x() + bar.get_width() / 2,
                val,
                label,
                ha="center",
                va="bottom",
                color="#F0F6FC",
                fontsize=8,
            )

    plt.tight_layout()
    return fig
