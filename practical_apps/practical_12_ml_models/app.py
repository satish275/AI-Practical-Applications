import streamlit as st
from logic import DATA, build_tree, knn_predict, tree_predict

st.set_page_config(page_title="Practical 12 | ML Models", page_icon="📊", layout="wide")
st.markdown("""<style>.stApp{background:linear-gradient(135deg,#08111f,#111d33);color:#e9f0ff}
.block-container{max-width:1050px;padding-top:2rem}.hero{padding:1.4rem 1.7rem;border:1px solid #31466c;border-radius:18px;background:#111c31}
.hero p{color:#b6c7e7}</style>""", unsafe_allow_html=True)
st.markdown('<div class="hero"><h1>📊 Practical 12 · Learning Models</h1><p>Compare k-Nearest Neighbors with a decision tree on a small flower dataset.</p></div>', unsafe_allow_html=True)
learn, experiment, viva = st.tabs(["Learn", "Train and compare", "Viva"])
with learn:
    st.write("k-NN classifies a point using nearby labeled examples. A decision tree splits the feature space using thresholds that reduce class impurity.")
    st.code("k-NN: find nearest training examples, vote\nDecision tree: choose feature splits, then follow a branch", language="text")
    st.caption("The bundled toy dataset makes this application self-contained and works offline.")
with experiment:
    c1, c2 = st.columns(2)
    k = c1.slider("Neighbors k", 1, 7, 3, 2)
    depth = c2.slider("Decision-tree depth", 1, 5, 3)
    train = [row for i, row in enumerate(DATA) if i % 3 != 0]
    test = [row for i, row in enumerate(DATA) if i % 3 == 0]
    tree = build_tree(train, max_depth=depth)
    knn_correct = sum(knn_predict(train, point, k=k) == label for point, label in test)
    tree_correct = sum(tree_predict(tree, point) == label for point, label in test)
    c1, c2 = st.columns(2)
    c1.metric("k-NN accuracy", f"{knn_correct/len(test):.1%}")
    c2.metric("Decision-tree accuracy", f"{tree_correct/len(test):.1%}")
    point = st.number_input("Measurement 1", 0.5, 7.0, 3.5, 0.1)
    width = st.number_input("Measurement 2", 0.0, 3.0, 1.2, 0.1)
    sample = (point, width)
    st.write(f"k-NN predicts **{knn_predict(train, sample, k=k)}**")
    st.write(f"Decision tree predicts **{tree_predict(tree, sample)}**")
    st.dataframe([{"Measurement 1": x[0], "Measurement 2": x[1], "Class": y} for x, y in DATA], hide_index=True, alt="Toy flower measurements and their classes")
with viva:
    st.markdown("**1. What is k in k-NN?** The number of nearby samples used to vote.")
    st.markdown("**2. What is overfitting?** Learning training detail that does not generalize to new samples.")
    st.markdown("**3. Why split train and test data?** To estimate performance on examples not used for fitting.")
