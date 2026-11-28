import streamlit as st
from logic import GRAPH, a_star

st.set_page_config(page_title="Practical 3 | Hospital A*", page_icon="🏥", layout="wide")
st.markdown("""<style>.stApp{background:linear-gradient(135deg,#08111f,#111d33);color:#e9f0ff}
.block-container{max-width:1100px;padding-top:2rem}.hero{padding:1.4rem 1.7rem;border:1px solid #31466c;border-radius:18px;background:#111c31}
.hero p{color:#b6c7e7}</style>""", unsafe_allow_html=True)
st.markdown('<div class="hero"><h1>🏥 Practical 3 · A* Hospital Robot</h1><p>Route medicine from the pharmacy to a hospital department and compare heuristics.</p></div>', unsafe_allow_html=True)
learn, experiment, viva = st.tabs(["Learn", "Plan delivery", "Viva"])
with learn:
    st.latex(r"f(n)=g(n)+h(n)")
    st.write("g(n) is the travel cost already paid. h(n) estimates the remaining distance. A* expands the location with the smallest estimated total.")
    st.graphviz_chart('graph hospital { Pharmacy -- Reception [label="2"]; Pharmacy -- Ward_A [label="4"]; Reception -- Ward_B [label="3"]; Reception -- Emergency [label="5"]; Ward_A -- Ward_B [label="2"]; Ward_A -- ICU [label="7"]; Ward_B -- Ward_C [label="3"]; Emergency -- Ward_C [label="2"]; Ward_C -- ICU [label="3"]; }', alt="Hospital locations and corridor travel costs")
with experiment:
    places = list(GRAPH)
    c1, c2, c3 = st.columns(3)
    start = c1.selectbox("Pick-up", places, index=places.index("Pharmacy"))
    goal = c2.selectbox("Delivery destination", places, index=places.index("ICU"))
    heuristic = c3.selectbox("Heuristic", ["zero", "manhattan", "euclidean"])
    compare = st.checkbox("Compare all three heuristics", True)
    if st.button("Plan route", type="primary"):
        kinds = ["zero", "manhattan", "euclidean"] if compare else [heuristic]
        results = []
        for kind in kinds:
            path, cost, expanded = a_star(start, goal, kind)
            results.append({"Heuristic": kind.title(), "Route": " → ".join(path), "Travel cost": cost, "Expanded": expanded})
        st.dataframe(results, hide_index=True, alt="A-star route and expansion count for each heuristic")
        st.success(f"Selected route: {results[kinds.index(heuristic)]['Route']}" if heuristic in kinds else f"Best route cost: {results[0]['Travel cost']}")
        st.caption("Zero heuristic is equivalent to Uniform-Cost Search.")
with viva:
    st.markdown("**1. What is g(n)?** Actual path cost from the start.")
    st.markdown("**2. What is h(n)?** Estimated remaining cost to the goal.")
    st.markdown("**3. Why use an admissible heuristic?** It avoids overestimating and preserves an optimal path.")
