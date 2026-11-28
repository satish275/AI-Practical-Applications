import streamlit as st
from logic import RULES, diagnose

st.set_page_config(page_title="Practical 5 | Expert System", page_icon="🛠️", layout="wide")
st.markdown("""<style>.stApp{background:linear-gradient(135deg,#08111f,#111d33);color:#e9f0ff}
.block-container{max-width:1050px;padding-top:2rem}.hero{padding:1.4rem 1.7rem;border:1px solid #31466c;border-radius:18px;background:#111c31}
.hero p{color:#b6c7e7}</style>""", unsafe_allow_html=True)
st.markdown('<div class="hero"><h1>🛠️ Practical 5 · Expert System</h1><p>A rule-based helper for common computer and network problems.</p></div>', unsafe_allow_html=True)
learn, experiment, viva = st.tabs(["Learn", "Troubleshoot", "Viva"])
with learn:
    st.write("An expert system stores facts and IF-THEN rules. It matches the facts supplied by a user and returns the conclusions of matching rules.")
    st.code("IF no_internet AND wifi_on\nTHEN suggest restarting the router", language="text")
    st.write("Available rules")
    st.dataframe([{"IF": " AND ".join(sorted(conditions)), "THEN": advice} for conditions, advice in RULES], hide_index=True, alt="Troubleshooting rules and their suggested conclusions")
with experiment:
    symptoms = st.multiselect("Select the observed symptoms", [
        "no_power", "power_light_off", "power_light_on", "screen_blank",
        "slow", "many_apps", "no_internet", "wifi_off", "wifi_on",
    ])
    if st.button("Get suggestions", type="primary"):
        results = diagnose(set(symptoms))
        if results:
            for i, answer in enumerate(results, 1):
                st.success(f"Suggestion {i}: {answer}")
        else:
            st.info("No rule matched these facts. Add symptoms or ask a technician.")
        st.caption(f"Facts supplied: {', '.join(symptoms) if symptoms else 'none'}")
with viva:
    st.markdown("**1. What is a knowledge base?** Facts and rules used by an expert system.")
    st.markdown("**2. What is inference?** Applying rules to known facts to derive conclusions.")
    st.markdown("**3. Is this a machine-learning model?** No; it uses explicit rules.")
