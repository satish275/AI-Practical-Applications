import streamlit as st
import logic

st.set_page_config(page_title="Practical 7 | Bayesian Network", page_icon="🌦️", layout="wide")
st.markdown("""<style>.stApp{background:linear-gradient(135deg,#08111f,#111d33);color:#e9f0ff}
.block-container{max-width:1050px;padding-top:2rem}.hero{padding:1.4rem 1.7rem;border:1px solid #31466c;border-radius:18px;background:#111c31}
.hero p{color:#b6c7e7}</style>""", unsafe_allow_html=True)
st.markdown('<div class="hero"><h1>🌦️ Practical 7 · Bayesian Network</h1><p>Update the probability of cloudy weather after observing wet grass.</p></div>', unsafe_allow_html=True)
learn, experiment, viva = st.tabs(["Learn", "Run inference", "Viva"])
with learn:
    st.write("A Bayesian network represents conditional dependencies. The joint probability is factored into a prior and conditional probability tables.")
    st.graphviz_chart('digraph weather { Cloudy -> Sprinkler; Cloudy -> Rain; Sprinkler -> WetGrass; Rain -> WetGrass; }', alt="Bayesian network dependencies for clouds, sprinkler, rain, and wet grass")
    st.latex(r"P(C,S,R,W)=P(C)P(S\mid C)P(R\mid C)P(W\mid S,R)")
with experiment:
    with st.expander("Adjust example probability tables", expanded=False):
        logic.P_C = st.slider("P(Cloudy)", 0.0, 1.0, 0.5, 0.05)
        p_s_cloudy = st.slider("P(Sprinkler | Cloudy)", 0.0, 1.0, 0.1, 0.05)
        p_s_clear = st.slider("P(Sprinkler | Clear)", 0.0, 1.0, 0.5, 0.05)
        p_r_cloudy = st.slider("P(Rain | Cloudy)", 0.0, 1.0, 0.8, 0.05)
        p_r_clear = st.slider("P(Rain | Clear)", 0.0, 1.0, 0.2, 0.05)
        logic.P_S = {True: p_s_cloudy, False: p_s_clear}
        logic.P_R = {True: p_r_cloudy, False: p_r_clear}
    wet = st.toggle("Observe wet grass", value=True)
    if st.button("Calculate posterior", type="primary"):
        probability = logic.infer({"wet_grass": wet})
        st.metric("P(Cloudy | observation)", f"{probability:.1%}")
        st.progress(probability)
        st.caption("Exact enumeration sums over all possible values of the hidden network variables.")
with viva:
    st.markdown("**1. What is conditional probability?** Probability of an event given observed evidence.")
    st.markdown("**2. What does the network graph show?** Which variables directly influence other variables.")
    st.markdown("**3. What is inference?** Computing a probability of interest from evidence and the CPTs.")
