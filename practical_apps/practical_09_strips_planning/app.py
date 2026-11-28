import streamlit as st
from logic import plan

st.set_page_config(page_title="Practical 9 | STRIPS Planning", page_icon="📦", layout="wide")
st.markdown("""<style>.stApp{background:linear-gradient(135deg,#08111f,#111d33);color:#e9f0ff}
.block-container{max-width:1050px;padding-top:2rem}.hero{padding:1.4rem 1.7rem;border:1px solid #31466c;border-radius:18px;background:#111c31}
.hero p{color:#b6c7e7}</style>""", unsafe_allow_html=True)
st.markdown('<div class="hero"><h1>📦 Practical 9 · STRIPS Planning</h1><p>Find a sequence of robot actions that moves a box to its target shelf.</p></div>', unsafe_allow_html=True)
learn, experiment, viva = st.tabs(["Learn", "Plan actions", "Viva"])
with learn:
    st.write("STRIPS represents a world with facts. Each action has preconditions and effects. A planner searches for actions that transform the start facts into the goal facts.")
    st.code("Move: precondition = robot at adjacent cell\nPick: precondition = robot and box at same cell\nDrop: effect = box at robot location", language="text")
    st.graphviz_chart('graph warehouse { A -- B -- C; }', alt="Three connected warehouse locations")
with experiment:
    c1, c2 = st.columns(2)
    box_start = c1.selectbox("Box starts at", ["A", "B", "C"], index=1)
    target = c2.selectbox("Target shelf", ["A", "B", "C"], index=2)
    if st.button("Find plan", type="primary"):
        steps = plan((box_start, box_start, False), (target, target, False))
        if steps is None:
            st.error("No plan exists for this setup.")
        else:
            st.success(f"Goal reached in {len(steps)} actions.")
            st.dataframe([{"Step": i, "Action": action} for i, action in enumerate(steps, 1)], hide_index=True, alt="Ordered plan of robot actions")
            st.caption("The robot begins at the box so that the initial state satisfies the pickup precondition.")
with viva:
    st.markdown("**1. What is a precondition?** A fact that must be true before an action can run.")
    st.markdown("**2. What is an effect?** A fact changed by an action.")
    st.markdown("**3. What is a goal state?** A state that satisfies the requested conditions.")
