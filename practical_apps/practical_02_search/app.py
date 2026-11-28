import streamlit as st
from logic import CAMPUS, bfs, dfs, ucs

st.set_page_config(page_title="Practical 2 | Search", page_icon="🧭", layout="wide")
st.markdown("""<style>.stApp{background:linear-gradient(135deg,#08111f,#111d33);color:#e9f0ff}
.block-container{max-width:1100px;padding-top:2rem}.hero{padding:1.4rem 1.7rem;border:1px solid #31466c;border-radius:18px;background:#111c31}
.hero p{color:#b6c7e7}</style>""", unsafe_allow_html=True)
st.markdown('<div class="hero"><h1>🧭 Practical 2 · Graph Search</h1><p>Compare BFS, DFS and Uniform-Cost Search on a campus route map.</p></div>', unsafe_allow_html=True)
learn, experiment, viva = st.tabs(["Learn", "Find a route", "Viva"])
with learn:
    st.write("BFS explores by number of edges, DFS follows a deep branch, and UCS expands the route with the least accumulated travel time.")
    st.code("BFS: queue (first in, first out)\nDFS: stack (last in, first out)\nUCS: priority queue ordered by path cost g(n)", language="text")
    st.graphviz_chart('graph campus { Hostel -- Canteen [label="2"]; Hostel -- MainBldg [label="4"]; Canteen -- Library [label="3"]; Canteen -- Garden [label="5"]; Library -- ExamHall [label="2"]; Library -- Garden [label="2"]; MainBldg -- Garden [label="3"]; Garden -- ExamHall [label="4"]; }', alt="Campus road graph with travel times")
with experiment:
    places = list(CAMPUS)
    c1, c2, c3 = st.columns(3)
    start = c1.selectbox("Start", places, index=places.index("Hostel"))
    goal = c2.selectbox("Destination", places, index=places.index("ExamHall"))
    method = c3.selectbox("Search method", ["BFS", "DFS", "UCS"])
    if st.button("Search route", type="primary"):
        if method == "BFS":
            path, expanded = bfs(CAMPUS, start, goal)
            cost = len(path) - 1 if path else None
        elif method == "DFS":
            path, expanded = dfs(CAMPUS, start, goal)
            cost = None
        else:
            path, cost, expanded = ucs(CAMPUS, start, goal)
        if path:
            st.success(" → ".join(path))
            a, b = st.columns(2)
            a.metric("Path cost", f"{cost} {'edges' if method == 'BFS' else 'minutes' if method == 'UCS' else 'not optimized'}")
            b.metric("Expanded locations", expanded)
            st.caption("BFS counts edges; UCS minimizes the supplied road times.")
        else:
            st.error("No route found.")
with viva:
    st.markdown("**1. When is BFS optimal?** When every edge has equal cost.")
    st.markdown("**2. What does UCS minimize?** The sum of edge costs along the route.")
    st.markdown("**3. What data structure does DFS use?** A stack.")
