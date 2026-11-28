import streamlit as st
import logic

st.set_page_config(page_title="Practical 6 | Map Coloring", page_icon="🗺️", layout="wide")
st.markdown("""<style>.stApp{background:linear-gradient(135deg,#08111f,#111d33);color:#e9f0ff}
.block-container{max-width:1050px;padding-top:2rem}.hero{padding:1.4rem 1.7rem;border:1px solid #31466c;border-radius:18px;background:#111c31}
.hero p{color:#b6c7e7}.region{padding:12px;border-radius:12px;text-align:center;color:#fff;font-weight:700}</style>""", unsafe_allow_html=True)
st.markdown('<div class="hero"><h1>🗺️ Practical 6 · Constraint Satisfaction</h1><p>Color the Australia map so neighboring regions never share a color.</p></div>', unsafe_allow_html=True)
learn, experiment, viva = st.tabs(["Learn", "Solve map", "Viva"])
with learn:
    st.write("A CSP has variables, domains, and constraints. Here, regions are variables, colors are domain values, and adjacent regions must differ.")
    st.code("Choose an uncolored region\nTry a color that conflicts with no neighbor\nBacktrack if a conflict appears", language="text")
    st.graphviz_chart('graph australia { WA -- NT; WA -- SA; NT -- SA; NT -- QLD; SA -- QLD; SA -- NSW; SA -- V; QLD -- NSW; NSW -- V; }', alt="Adjacency graph of Australian states and territories")
with experiment:
    palette = st.selectbox("Available colors", [3, 4], format_func=lambda n: f"{n} colors")
    logic.COLORS = ("Red", "Green", "Blue", "Gold")[:palette]
    if st.button("Solve with backtracking", type="primary"):
        solution = logic.solve({})
        if solution:
            st.success(f"Found a valid assignment using {palette} colors.")
            color_hex = {"Red": "#d94f5c", "Green": "#188c79", "Blue": "#3977c8", "Gold": "#bc8b17"}
            cols = st.columns(4)
            for i, (region, color) in enumerate(solution.items()):
                cols[i % 4].markdown(f'<div class="region" style="background:{color_hex[color]}">{region}<br>{color}</div>', unsafe_allow_html=True)
            st.dataframe([{"Region": r, "Color": c, "Neighbors": ", ".join(sorted(logic.NEIGHBORS[r]))} for r, c in solution.items()], hide_index=True, alt="Map coloring solution and neighboring regions")
            valid = all(solution[r] != solution[n] for r, ns in logic.NEIGHBORS.items() for n in ns)
            st.metric("Constraint check", "PASS" if valid else "FAIL")
        else:
            st.error("No solution found with this palette.")
with viva:
    st.markdown("**1. What is a variable?** A region that must receive a color.")
    st.markdown("**2. What is a domain?** The available colors for each region.")
    st.markdown("**3. Why backtrack?** To undo a choice when it makes the remaining constraints impossible.")
