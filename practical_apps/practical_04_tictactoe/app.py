import streamlit as st
from logic import best_move, score

st.set_page_config(page_title="Practical 4 | Game AI", page_icon="⭕", layout="wide")
st.markdown("""<style>.stApp{background:linear-gradient(135deg,#08111f,#111d33);color:#e9f0ff}
.block-container{max-width:900px;padding-top:2rem}.hero{padding:1.4rem 1.7rem;border:1px solid #31466c;border-radius:18px;background:#111c31}
.hero p{color:#b6c7e7}</style>""", unsafe_allow_html=True)
st.markdown('<div class="hero"><h1>⭕ Practical 4 · Tic-Tac-Toe AI</h1><p>Play as O against an AI using Minimax or Alpha-Beta pruning.</p></div>', unsafe_allow_html=True)
learn, play, viva = st.tabs(["Learn", "Play", "Viva"])
with learn:
    st.write("Minimax explores possible game states. The AI maximizes its score while assuming the human minimizes it. Alpha-Beta skips branches that cannot change the final decision.")
    st.code("AI win  = +1\nDraw     =  0\nHuman win= -1\nAlpha-Beta prunes when beta <= alpha", language="text")
with play:
    mode = st.radio("AI algorithm", ["Alpha-Beta", "Minimax"], horizontal=True, key="ai_mode")
    if "ttt_board" not in st.session_state:
        st.session_state.ttt_board = [" "] * 9
    board = st.session_state.ttt_board
    result = score(board)
    if st.button("New game"):
        st.session_state.ttt_board = [" "] * 9
        st.rerun()
    st.caption("You are O · AI is X")
    for r in range(3):
        cols = st.columns(3)
        for c in range(3):
            i = 3*r+c
            text = board[i] if board[i] != " " else str(i + 1)
            if cols[c].button(text, key=f"cell_{i}", use_container_width=True, disabled=(board[i] != " " or result is not None)):
                board[i] = "O"
                if score(board) is None:
                    move = best_move(board, prune=(mode == "Alpha-Beta"))
                    if move is not None:
                        board[move] = "X"
                st.session_state.ttt_board = board
                st.rerun()
    result = score(st.session_state.ttt_board)
    if result is None:
        st.info("Choose an empty square to play.")
    elif result == 1:
        st.error("The AI wins this round.")
    elif result == -1:
        st.success("You beat the AI!")
    else:
        st.warning("The game is a draw.")
with viva:
    st.markdown("**1. What does Minimax do?** It chooses a move by evaluating future game states.")
    st.markdown("**2. What do alpha and beta represent?** Bounds on the best values found by the maximizing and minimizing players.")
    st.markdown("**3. Does pruning change the best move?** No; it reduces unnecessary search.")
