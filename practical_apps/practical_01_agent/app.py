import streamlit as st
from logic import reflex_agent

st.set_page_config(page_title="Practical 1 | AI Agent", page_icon="🤖", layout="wide")
st.markdown("""<style>
.stApp{background:linear-gradient(135deg,#08111f,#111d33);color:#e9f0ff}
.block-container{max-width:1100px;padding-top:2rem}
.hero{padding:1.4rem 1.7rem;border:1px solid #31466c;border-radius:18px;background:#111c31}
.hero p{color:#b6c7e7}.tile{padding:20px 8px;border-radius:14px;text-align:center;font-weight:700}
</style>""", unsafe_allow_html=True)
st.markdown('<div class="hero"><h1>🤖 Practical 1 · Simple AI Agent</h1><p>Explore a reflex agent that senses a room tile and chooses an action.</p></div>', unsafe_allow_html=True)
learn, experiment, viva = st.tabs(["Learn", "Run the agent", "Viva"])
with learn:
    st.subheader("Sense → decide → act")
    st.write("The robot uses only its current percept. Dirty means Suck; Clean means Move. Its goal is to leave every tile clean.")
    st.code("percept = room[position]\naction = reflex_agent(percept)\nif action == 'Suck':\n    room[position] = 'Clean'", language="python")
    st.info("This is a simple reflex agent: its rule maps the current percept directly to an action.")
with experiment:
    count = st.slider("Room length", 3, 10, 5)
    dirty = st.multiselect("Choose dirty tiles", list(range(count)), default=list(dict.fromkeys([0, 2, count-1])), format_func=lambda i: f"Tile {i+1}")
    if st.button("Run cleaning pass", type="primary", width="stretch"):
        room = ["Dirty" if i in dirty else "Clean" for i in range(count)]
        rows = []
        cols = st.columns(count)
        for i, percept in enumerate(room):
            action = reflex_agent(percept)
            if action == "Suck":
                room[i] = "Clean"
            rows.append({"Tile": i+1, "Percept": percept, "Action": action, "After": room[i]})
            color = "#7c2d35" if percept == "Dirty" else "#155d56"
            label = "🟤 DIRTY" if percept == "Dirty" else "🟢 CLEAN"
            cols[i].markdown(f'<div class="tile" style="background:{color}">{label}<br>Robot {action}</div>', unsafe_allow_html=True)
        st.dataframe(rows, hide_index=True, alt="Cleaning actions and resulting tile states")
        st.success(f"Goal reached: {all(tile == 'Clean' for tile in room)}")
with viva:
    st.markdown("**1. What is an agent?** Something that observes its environment and takes actions.")
    st.markdown("**2. What is the percept here?** The cleanliness of the current tile.")
    st.markdown("**3. What is the goal test?** Checking that every tile is clean.")
