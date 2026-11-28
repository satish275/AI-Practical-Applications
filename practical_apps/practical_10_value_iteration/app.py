import streamlit as st
import logic

st.set_page_config(page_title="Practical 10 | Value Iteration", page_icon="🎯", layout="wide")
st.markdown("""<style>.stApp{background:linear-gradient(135deg,#08111f,#111d33);color:#e9f0ff}
.block-container{max-width:1050px;padding-top:2rem}.hero{padding:1.4rem 1.7rem;border:1px solid #31466c;border-radius:18px;background:#111c31}
.hero p{color:#b6c7e7}</style>""", unsafe_allow_html=True)
st.markdown('<div class="hero"><h1>🎯 Practical 10 · Value Iteration</h1><p>Compute state values and a policy for a grid-world Markov Decision Process.</p></div>', unsafe_allow_html=True)
learn, experiment, viva = st.tabs(["Learn", "Solve grid", "Viva"])
with learn:
    st.latex(r"V_{k+1}(s)=R(s)+\gamma\max_a V_k(s')")
    st.write("Value iteration repeatedly applies the Bellman update until values stop changing. The policy selects the action with the highest expected next-state value.")
    st.graphviz_chart('digraph mdp { Start -> Safe; Start -> Goal; Safe -> Goal; Safe -> Trap; }')
with experiment:
    c1, c2 = st.columns(2)
    logic.GAMMA = c1.slider("Discount factor gamma", 0.50, 0.99, 0.90, 0.01)
    logic.STEP_REWARD = c2.slider("Reward for each move", -0.20, 0.0, -0.04, 0.01)
    if st.button("Run value iteration", type="primary"):
        values = logic.value_iteration()
        st.subheader("State values")
        st.dataframe([[("WALL" if (r, c) in logic.WALLS else f"{values[(r, c)]:.3f}") for c in range(logic.COLS)] for r in range(logic.ROWS)], hide_index=True, alt="Value estimates for each grid world state")
        policy = []
        for r in range(logic.ROWS):
            row = []
            for c in range(logic.COLS):
                state = (r, c)
                if state in logic.WALLS:
                    row.append("■")
                elif state in logic.TERMINALS:
                    row.append("+" if logic.TERMINALS[state] > 0 else "-")
                else:
                    action = max(logic.ACTIONS, key=lambda a: values[logic.transition(state, a)])
                    row.append(action)
            policy.append("  ".join(row))
        st.subheader("Greedy policy")
        st.code("\n".join(policy), language="text")
with viva:
    st.markdown("**1. What does gamma control?** How strongly future rewards are discounted.")
    st.markdown("**2. What is a policy?** A mapping from states to actions.")
    st.markdown("**3. When does value iteration stop?** When the largest value update falls below a small threshold.")
