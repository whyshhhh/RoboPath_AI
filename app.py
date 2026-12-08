import streamlit as st
import matplotlib.pyplot as plt

from algorithms import ALGORITHMS, ALGORITHM_DESCRIPTIONS
from modules.grid import GridEnvironment
from modules.visualization import render_grid_figure, render_comparison_charts
from modules.robot import RobotSimulator
from modules.comparison import run_all_algorithms, save_results_csv

st.set_page_config(
    page_title="RoboPath AI — Path Planning Simulator",
    page_icon="🤖",
    layout="wide",
)

# Custom styling
st.markdown(
    """
    <style>
    .main-header {
        font-size: 2.1rem;
        font-weight: 800;
        color: #58A6FF;
        margin-bottom: 0.2rem;
    }
    .sub-header {
        font-size: 1.0rem;
        color: #8B949E;
        margin-bottom: 1.2rem;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

# Initialize session state
if "env" not in st.session_state:
    env = GridEnvironment(20, 20)
    env.generate_warehouse_preset()
    st.session_state.env = env

if "last_result" not in st.session_state:
    st.session_state.last_result = None

if "comparison_df" not in st.session_state:
    st.session_state.comparison_df = None

env: GridEnvironment = st.session_state.env

st.markdown('<div class="main-header">🤖 RoboPath AI — Intelligent Robot Navigation Simulator</div>', unsafe_allow_html=True)
st.markdown(
    '<div class="sub-header">20×20 Warehouse Path Planning & Comparative Analysis of Uninformed and Informed AI Search Algorithms</div>',
    unsafe_allow_html=True,
)

# Sidebar Controls
with st.sidebar:
    st.header("⚙️ Environment Controls")

    preset_col1, preset_col2 = st.columns(2)
    with preset_col1:
        if st.button("🏭 Warehouse", use_container_width=True):
            env.generate_warehouse_preset()
            st.session_state.last_result = None
            st.rerun()
    with preset_col2:
        if st.button("🧹 Clear Grid", use_container_width=True):
            env.reset()
            st.session_state.last_result = None
            st.rerun()

    density = st.slider("Random Obstacle Density", 0.05, 0.50, 0.25, 0.05)
    rand_col1, rand_col2 = st.columns(2)
    with rand_col1:
        if st.button("🎲 Random Maze", use_container_width=True):
            env.generate_random_obstacles(density=density)
            st.session_state.last_result = None
            st.rerun()
    with rand_col2:
        if st.button("🚫 Blocked Trap", use_container_width=True):
            env.generate_unsolvable_trap()
            st.session_state.last_result = None
            st.rerun()

    st.divider()
    st.subheader("📍 Start & Destination")
    s_col1, s_col2 = st.columns(2)
    with s_col1:
        start_r = st.number_input("Start Row", 0, 19, env.start[0])
        goal_r = st.number_input("Goal Row", 0, 19, env.goal[0])
    with s_col2:
        start_c = st.number_input("Start Col", 0, 19, env.start[1])
        goal_c = st.number_input("Goal Col", 0, 19, env.goal[1])

    if st.button("Update Start / Goal", use_container_width=True):
        env.set_start(int(start_r), int(start_c))
        env.set_goal(int(goal_r), int(goal_c))
        st.session_state.last_result = None
        st.rerun()

    st.subheader("🧱 Manual Obstacle Editor")
    obs_col1, obs_col2 = st.columns(2)
    with obs_col1:
        obs_r = st.number_input("Cell Row", 0, 19, 5)
    with obs_col2:
        obs_c = st.number_input("Cell Col", 0, 19, 5)
    if st.button("Toggle Obstacle at Cell", use_container_width=True):
        env.toggle_obstacle(int(obs_r), int(obs_c))
        st.session_state.last_result = None
        st.rerun()

    st.divider()
    st.header("🧠 Simulation Settings")
    selected_algo = st.selectbox("Select Pathfinding Algorithm", list(ALGORITHMS.keys()))
    robot_speed = st.slider("Animation Step Delay (sec)", 0.01, 0.30, 0.05, 0.01)
    animate_explore = st.checkbox("Animate Node Exploration", value=True)

# Main Navigation Tabs
tab_sim, tab_compare, tab_guide = st.tabs(
    ["🧭 Simulator & Robot Navigation", "📊 Performance Analysis", "📚 Algorithm Guide & Architecture"]
)

# TAB 1: SIMULATOR
with tab_sim:
    col_grid, col_info = st.columns([1.45, 1.0])

    with col_info:
        st.subheader(f"Selected: {selected_algo}")
        desc = ALGORITHM_DESCRIPTIONS[selected_algo]
        st.info(desc["description"])

        m1, m2 = st.columns(2)
        m1.metric("Category", desc["type"])
        m2.metric("Optimal?", desc["optimal"])

        btn_run, btn_instant = st.columns(2)
        run_animated = btn_run.button("▶️ Run Animated Simulation", type="primary", use_container_width=True)
        run_instant = btn_instant.button("⚡ Instant Solve", use_container_width=True)

        if st.session_state.last_result is not None:
            res = st.session_state.last_result
            st.divider()
            st.subheader("📈 Run Metrics")
            r1, r2, r3 = st.columns(3)
            r1.metric("Explored Nodes", res["explored_count"])
            r2.metric("Path Cost", res["path_cost"] if res["found"] else "N/A")
            r3.metric("Time (ms)", f"{res['execution_time_ms']:.3f}")

            if res["found"]:
                st.success(f"Status: Valid path found ({res['path_length']} cells).")
            else:
                st.error("Status: No path exists between Start and Goal.")

    with col_grid:
        plot_placeholder = st.empty()
        simulator = RobotSimulator(robot_icon_path="assets/robot.png")

        if run_animated:
            algo_fn = ALGORITHMS[selected_algo]
            result = algo_fn(env.grid, env.start, env.goal)
            st.session_state.last_result = result
            simulator.animate_search_and_robot(
                placeholder=plot_placeholder,
                grid=env.grid,
                start=env.start,
                goal=env.goal,
                result=result,
                step_delay=robot_speed,
                animate_exploration=animate_explore,
            )
        elif run_instant:
            algo_fn = ALGORITHMS[selected_algo]
            result = algo_fn(env.grid, env.start, env.goal)
            st.session_state.last_result = result
            st.rerun()
        else:
            res = st.session_state.last_result
            fig = render_grid_figure(
                grid=env.grid,
                start=env.start,
                goal=env.goal,
                explored=res["explored"] if res else None,
                path=res["path"] if res else None,
                robot_pos=res["path"][-1] if (res and res["found"]) else env.start,
                title=f"{res['algorithm']}" if res else "20×20 Warehouse Grid — Ready",
            )
            plot_placeholder.pyplot(fig)
            plt.close(fig)

# TAB 2: PERFORMANCE ANALYSIS
with tab_compare:
    st.subheader("Benchmark All Six Algorithms on Current Grid")
    st.write(
        "Runs BFS, DFS, UCS, Greedy Best-First, A*, and IDA* on the active 20×20 environment "
        "to compare explored nodes, path optimality, and execution time."
    )

    if st.button("🚀 Run Full 6-Algorithm Benchmark", type="primary"):
        df, _ = run_all_algorithms(env.grid, env.start, env.goal)
        st.session_state.comparison_df = df
        save_results_csv(df, "results/comparison_results.csv")
        st.success("Benchmark completed and saved to `results/comparison_results.csv`.")

    if st.session_state.comparison_df is not None:
        df = st.session_state.comparison_df
        st.dataframe(df, use_container_width=True, hide_index=True)

        chart_fig = render_comparison_charts(df)
        st.pyplot(chart_fig)
        plt.close(chart_fig)

        csv_bytes = df.to_csv(index=False).encode("utf-8")
        st.download_button(
            label="📥 Download Comparison CSV",
            data=csv_bytes,
            file_name="comparison_results.csv",
            mime="text/csv",
        )
    else:
        st.info("Click **Run Full 6-Algorithm Benchmark** above to generate comparison tables and graphs.")

# TAB 3: ALGORITHM GUIDE
with tab_guide:
    st.subheader("AI Search Algorithms Reference")
    for algo_name, details in ALGORITHM_DESCRIPTIONS.items():
        with st.expander(f"{algo_name} — {details['type']}", expanded=True):
            st.write(details["description"])
            c1, c2, c3, c4 = st.columns(4)
            c1.write(f"**Complete:** {details['complete']}")
            c2.write(f"**Optimal:** {details['optimal']}")
            c3.write(f"**Time:** `{details['time_complexity']}`")
            c4.write(f"**Space:** `{details['space_complexity']}`")
