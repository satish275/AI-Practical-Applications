import contextlib
import io
import streamlit as st
from logic import forward_chain

st.set_page_config(page_title="Practical 11 | Logic Inference", page_icon="🧩", layout="wide")
st.markdown("""<style>.stApp{background:linear-gradient(135deg,#08111f,#111d33);color:#e9f0ff}
.block-container{max-width:1050px;padding-top:2rem}.hero{padding:1.4rem 1.7rem;border:1px solid #31466c;border-radius:18px;background:#111c31}
.hero p{color:#b6c7e7}</style>""", unsafe_allow_html=True)
st.markdown('<div class="hero"><h1>🧩 Practical 11 · Logic Inference</h1><p>Apply propositional Horn rules to derive facts from an initial knowledge base.</p></div>', unsafe_allow_html=True)
learn, experiment, viva = st.tabs(["Learn", "Infer facts", "Viva"])
with learn:
    st.write("Forward chaining starts from known facts. Whenever all premises of a rule are true, it adds that rule's conclusion. It repeats until no new fact can be derived.")
    st.code("IF has_feathers THEN bird\nIF bird AND cannot_fly THEN penguin\nIF bird AND can_fly THEN flying_bird", language="text")
with experiment:
    facts = st.multiselect("Known facts", ["has_feathers", "cannot_fly", "can_fly"], default=["has_feathers", "cannot_fly"])
    query = st.selectbox("Query", ["bird", "penguin", "flying_bird", "cannot_fly"])
    if st.button("Run inference", type="primary"):
        output = io.StringIO()
        with contextlib.redirect_stdout(output):
            result = forward_chain(set(facts))
        st.write("Derived facts")
        st.success(", ".join(sorted(result)))
        st.metric(f"Is {query} known?", "YES" if query in result else "NO")
        if output.getvalue().strip():
            st.caption("Inference trace")
            st.code(output.getvalue(), language="text")
with viva:
    st.markdown("**1. What is a proposition?** A statement that can be true or false.")
    st.markdown("**2. What is modus ponens?** From P and P implies Q, infer Q.")
    st.markdown("**3. What is forward chaining?** Repeatedly firing rules whose premises are known.")
