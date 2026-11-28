import streamlit as st
from logic import LABELS, MESSAGES, predict, train

st.set_page_config(page_title="Practical 8 | Spam Classifier", page_icon="📨", layout="wide")
st.markdown("""<style>.stApp{background:linear-gradient(135deg,#08111f,#111d33);color:#e9f0ff}
.block-container{max-width:1050px;padding-top:2rem}.hero{padding:1.4rem 1.7rem;border:1px solid #31466c;border-radius:18px;background:#111c31}
.hero p{color:#b6c7e7}</style>""", unsafe_allow_html=True)
st.markdown('<div class="hero"><h1>📨 Practical 8 · Spam Text Classifier</h1><p>Train a small Naive Bayes model and inspect its message prediction.</p></div>', unsafe_allow_html=True)
learn, experiment, viva = st.tabs(["Learn", "Classify message", "Viva"])
with learn:
    st.write("Multinomial Naive Bayes estimates word probabilities for each class. Laplace smoothing gives unseen words a small nonzero probability.")
    st.code("score(class) = log prior + sum(log word likelihoods)\nChoose the class with the largest score", language="text")
    st.metric("Training examples", len(MESSAGES))
    st.dataframe([{"Message": m, "Label": label} for m, label in zip(MESSAGES, LABELS)], hide_index=True, alt="Labeled sample messages used to train the spam classifier")
with experiment:
    message = st.text_area("Enter a message", placeholder="Example: claim your free prize today")
    if st.button("Classify", type="primary"):
        if not message.strip():
            st.warning("Enter a message first.")
        else:
            label, confidence = predict(message, train(MESSAGES, LABELS))
            st.metric("Prediction", label.upper())
            st.progress(confidence, text=f"Model confidence: {confidence:.1%}")
            st.caption("This small demo dataset is for learning and is not suitable for production filtering.")
with viva:
    st.markdown("**1. Why Naive Bayes?** It is a simple probabilistic text-classification method.")
    st.markdown("**2. What is Laplace smoothing?** Adding a small count to avoid zero word likelihoods.")
    st.markdown("**3. Does confidence guarantee correctness?** No; it depends on the training examples and model assumptions.")
