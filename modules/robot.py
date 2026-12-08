import time
import matplotlib.pyplot as plt
import streamlit as st
from modules.visualization import render_grid_figure


class RobotSimulator:
    """Animates the virtual 2D warehouse robot along a calculated path."""

    def __init__(self, robot_icon_path: str = "assets/robot.png"):
        self.robot_icon_path = robot_icon_path

    def animate_search_and_robot(
        self,
        placeholder,
        grid,
        start: tuple[int, int],
        goal: tuple[int, int],
        result: dict,
        step_delay: float = 0.05,
        animate_exploration: bool = True,
    ):
        """Animate node exploration followed by step-by-step robot movement."""
        explored = result.get("explored", [])
        path = result.get("path", [])
        algo_name = result.get("algorithm", "Search")

        # Phase 4: Algorithm exploration animation
        if animate_exploration and explored:
            batch_size = max(1, len(explored) // 25)
            for idx in range(1, len(explored) + 1, batch_size):
                fig = render_grid_figure(
                    grid=grid,
                    start=start,
                    goal=goal,
                    explored=explored[:idx],
                    path=None,
                    robot_pos=start,
                    robot_icon_path=self.robot_icon_path,
                    title=f"{algo_name} — Exploring ({min(idx, len(explored))}/{len(explored)} nodes)",
                )
                placeholder.pyplot(fig)
                plt.close(fig)
                time.sleep(max(0.01, step_delay * 0.4))

        if not result.get("found") or not path:
            fig = render_grid_figure(
                grid=grid,
                start=start,
                goal=goal,
                explored=explored,
                path=[],
                robot_pos=start,
                robot_icon_path=self.robot_icon_path,
                title=f"{algo_name} — No Valid Path Found!",
            )
            placeholder.pyplot(fig)
            plt.close(fig)
            st.error("Navigation Failed: Destination is completely blocked by obstacles.")
            return

        # Phase 5: Robot traversal animation along final path
        for step_idx, pos in enumerate(path):
            fig = render_grid_figure(
                grid=grid,
                start=start,
                goal=goal,
                explored=explored,
                path=path,
                robot_pos=pos,
                robot_icon_path=self.robot_icon_path,
                title=f"{algo_name} — Robot Moving (Step {step_idx}/{len(path) - 1})",
            )
            placeholder.pyplot(fig)
            plt.close(fig)
            time.sleep(step_delay)

        st.success(
            f"Destination Reached! Robot arrived at {goal} in {len(path) - 1} steps "
            f"({result['explored_count']} nodes explored, {result['execution_time_ms']:.2f} ms)."
        )
