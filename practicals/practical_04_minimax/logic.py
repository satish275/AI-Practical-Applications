"""
Practical 4: AI Game Arena
Minimax + Alpha-Beta for Tic-Tac-Toe, Connect Four, and Nim.
"""

import copy
import math
import random
import time

# =============================================================================
# TIC-TAC-TOE  (Human = O, AI = X)  -- full tree search is feasible
# =============================================================================

WINNING_COMBINATIONS = [
    [0, 1, 2], [3, 4, 5], [6, 7, 8],
    [0, 3, 6], [1, 4, 7], [2, 5, 8],
    [0, 4, 8], [2, 4, 6],
]


def check_winner(board):
    for a, b, c in WINNING_COMBINATIONS:
        if board[a] and board[a] == board[b] == board[c]:
            return board[a]
    if "" not in board and None not in board:
        return "Draw"
    return None


def get_available_moves(board):
    return [i for i, val in enumerate(board) if val == "" or val is None]


def _ttt_terminal_score(board, depth, ai="X", human="O"):
    winner = check_winner(board)
    if winner == ai:
        return 10 - depth
    if winner == human:
        return depth - 10
    if winner == "Draw":
        return 0
    return None


def _ttt_minimax(board, depth, maximizing, ai, human, counter, use_ab, alpha, beta):
    counter[0] += 1
    term = _ttt_terminal_score(board, depth, ai, human)
    if term is not None:
        return term

    if maximizing:
        best = -math.inf
        for move in get_available_moves(board):
            board[move] = ai
            val = _ttt_minimax(board, depth + 1, False, ai, human, counter, use_ab, alpha, beta)
            board[move] = ""
            best = max(best, val)
            if use_ab:
                alpha = max(alpha, val)
                if beta <= alpha:
                    break
        return best

    best = math.inf
    for move in get_available_moves(board):
        board[move] = human
        val = _ttt_minimax(board, depth + 1, True, ai, human, counter, use_ab, alpha, beta)
        board[move] = ""
        best = min(best, val)
        if use_ab:
            beta = min(beta, val)
            if beta <= alpha:
                break
    return best


def ttt_ai_move(board, algorithm="alphabeta", difficulty="hard"):
    """AI plays X. Human plays O."""
    t0 = time.perf_counter()
    clean = [v if v in ("X", "O") else "" for v in board]
    moves = get_available_moves(clean)
    winner_now = check_winner(clean)
    if winner_now or not moves:
        return {
            "game": "ttt",
            "best_move": None,
            "board": clean,
            "winner": winner_now,
            "stats": _empty_stats(algorithm, difficulty, 0),
        }

    # Easy: sometimes random
    if difficulty == "easy" and random.random() < 0.45:
        move = random.choice(moves)
        clean[move] = "X"
        ms = round((time.perf_counter() - t0) * 1000, 3)
        return {
            "game": "ttt",
            "best_move": move,
            "board": clean,
            "winner": check_winner(clean),
            "stats": _empty_stats(algorithm, difficulty, 1, ms, depth=1, note="Easy: random/non-optimal move"),
        }

    use_ab = algorithm != "minimax"
    # Compare both for analysis panel when hard+alphabeta
    mm_counter = [0]
    if difficulty == "hard":
        for m in moves:
            b2 = copy.deepcopy(clean)
            b2[m] = "X"
            _ttt_minimax(b2, 0, False, "X", "O", mm_counter, False, -math.inf, math.inf)

    ab_counter = [0]
    best_move, best_score = None, -math.inf
    move_evals = []
    for m in moves:
        clean[m] = "X"
        score = _ttt_minimax(clean, 0, False, "X", "O", ab_counter, use_ab, -math.inf, math.inf)
        clean[m] = ""
        move_evals.append({"move": m, "score": score})
        if score > best_score:
            best_score, best_move = score, m

    # Medium: occasionally pick 2nd best
    if difficulty == "medium" and len(move_evals) > 1 and random.random() < 0.35:
        ranked = sorted(move_evals, key=lambda x: x["score"], reverse=True)
        best_move = ranked[1]["move"]
        best_score = ranked[1]["score"]

    clean[best_move] = "X"
    ms = round((time.perf_counter() - t0) * 1000, 3)
    mm_nodes = mm_counter[0] if mm_counter[0] else ab_counter[0]
    ab_nodes = ab_counter[0]
    saved = round(((mm_nodes - ab_nodes) / mm_nodes * 100), 1) if use_ab and mm_nodes else 0

    return {
        "game": "ttt",
        "best_move": best_move,
        "best_score": best_score,
        "board": clean,
        "winner": check_winner(clean),
        "move_evaluations": move_evals,
        "stats": {
            "algorithm": "Alpha-Beta" if use_ab else "Minimax",
            "difficulty": difficulty.title(),
            "moves_evaluated": ab_nodes,
            "pure_minimax_nodes": mm_nodes,
            "alpha_beta_nodes": ab_nodes,
            "branches_pruned": max(0, mm_nodes - ab_nodes) if use_ab else 0,
            "computation_saved_pct": saved,
            "search_depth": 9,
            "thinking_ms": ms,
            "thinking_sec": round(ms / 1000, 4),
        },
    }


def get_ai_decision(board, algorithm="alphabeta", difficulty="hard"):
    """
    Backward-compatible wrapper.
    Legacy boards used Human=X / AI=O. New arena uses Human=O / AI=X.
    If board contains X moves but no O (legacy human-first), swap roles for AI=O path.
    """
    clean = [v if v in ("X", "O") else "" for v in board]
    x_count = clean.count("X")
    o_count = clean.count("O")

    # Legacy: human just played X -> AI responds as O
    if x_count > o_count:
        return _legacy_ai_as_o(clean, algorithm, difficulty)

    # New arena: human just played O -> AI responds as X
    return ttt_ai_move(clean, algorithm=algorithm, difficulty=difficulty)


def _legacy_ai_as_o(board, algorithm, difficulty):
    """Original API: AI plays O against human X."""
    t0 = time.perf_counter()
    moves = get_available_moves(board)
    if not moves:
        return {"best_move": None, "winner": check_winner(board), "board": board, "stats": _empty_stats(algorithm, difficulty, 0)}

    use_ab = algorithm != "minimax"
    mm_c, ab_c = [0], [0]
    for m in moves:
        b = copy.deepcopy(board)
        b[m] = "O"
        _ttt_minimax(b, 0, False, "O", "X", mm_c, False, -math.inf, math.inf)

    best_move, best_score = None, -math.inf
    evals = []
    for m in moves:
        board[m] = "O"
        s = _ttt_minimax(board, 0, False, "O", "X", ab_c, use_ab, -math.inf, math.inf)
        board[m] = ""
        evals.append({"move": m, "score": s})
        if s > best_score:
            best_score, best_move = s, m

    board[best_move] = "O"
    ms = round((time.perf_counter() - t0) * 1000, 3)
    saved = round(((mm_c[0] - ab_c[0]) / mm_c[0] * 100), 1) if mm_c[0] else 0
    return {
        "best_move": best_move,
        "best_score": best_score,
        "winner": check_winner(board),
        "board": board,
        "move_evaluations": evals,
        "stats": {
            "algorithm": "Alpha-Beta" if use_ab else "Minimax",
            "difficulty": difficulty.title(),
            "moves_evaluated": ab_c[0],
            "pure_minimax_nodes": mm_c[0],
            "alpha_beta_nodes": ab_c[0],
            "branches_pruned": max(0, mm_c[0] - ab_c[0]),
            "computation_saved_pct": saved,
            "search_depth": 9,
            "thinking_ms": ms,
            "thinking_sec": round(ms / 1000, 4),
        },
    }


# =============================================================================
# CONNECT FOUR  (Human = R, AI = Y) -- depth-limited + evaluation
# =============================================================================

C4_ROWS, C4_COLS = 6, 7
C4_DEPTH = {"easy": 2, "medium": 3, "hard": 4}


def c4_empty_board():
    return [["" for _ in range(C4_COLS)] for _ in range(C4_ROWS)]


def c4_valid_columns(board):
    return [c for c in range(C4_COLS) if board[0][c] == ""]


def c4_drop(board, col, piece):
    b = [row[:] for row in board]
    for r in range(C4_ROWS - 1, -1, -1):
        if b[r][col] == "":
            b[r][col] = piece
            return b, r
    return b, None


def c4_window_score(window, piece):
    opp = "R" if piece == "Y" else "Y"
    score = 0
    if window.count(piece) == 4:
        score += 100000
    elif window.count(piece) == 3 and window.count("") == 1:
        score += 100
    elif window.count(piece) == 2 and window.count("") == 2:
        score += 10
    if window.count(opp) == 3 and window.count("") == 1:
        score -= 120
    if window.count(opp) == 4:
        score -= 100000
    return score


def c4_evaluate(board, piece="Y"):
    score = 0
    # Center control
    center = [board[r][C4_COLS // 2] for r in range(C4_ROWS)]
    score += center.count(piece) * 6

    # Horizontal
    for r in range(C4_ROWS):
        for c in range(C4_COLS - 3):
            score += c4_window_score(board[r][c:c + 4], piece)
    # Vertical
    for c in range(C4_COLS):
        col = [board[r][c] for r in range(C4_ROWS)]
        for r in range(C4_ROWS - 3):
            score += c4_window_score(col[r:r + 4], piece)
    # Diagonals
    for r in range(C4_ROWS - 3):
        for c in range(C4_COLS - 3):
            score += c4_window_score([board[r + i][c + i] for i in range(4)], piece)
            score += c4_window_score([board[r + 3 - i][c + i] for i in range(4)], piece)
    return score


def c4_winner(board):
    for piece in ("R", "Y"):
        # Horizontal
        for r in range(C4_ROWS):
            for c in range(C4_COLS - 3):
                if all(board[r][c + i] == piece for i in range(4)):
                    return piece
        # Vertical
        for c in range(C4_COLS):
            for r in range(C4_ROWS - 3):
                if all(board[r + i][c] == piece for i in range(4)):
                    return piece
        # Diagonals
        for r in range(C4_ROWS - 3):
            for c in range(C4_COLS - 3):
                if all(board[r + i][c + i] == piece for i in range(4)):
                    return piece
                if all(board[r + 3 - i][c + i] == piece for i in range(4)):
                    return piece
    if all(board[0][c] != "" for c in range(C4_COLS)):
        return "Draw"
    return None


def _c4_minimax(board, depth, maximizing, use_ab, alpha, beta, counter):
    counter[0] += 1
    winner = c4_winner(board)
    if winner == "Y":
        return 1000000 + depth
    if winner == "R":
        return -1000000 - depth
    if winner == "Draw" or depth == 0:
        return c4_evaluate(board, "Y")

    cols = c4_valid_columns(board)
    # Prefer center columns first (move ordering helps alpha-beta)
    cols.sort(key=lambda c: abs(c - C4_COLS // 2))

    if maximizing:
        best = -math.inf
        for col in cols:
            nxt, _ = c4_drop(board, col, "Y")
            val = _c4_minimax(nxt, depth - 1, False, use_ab, alpha, beta, counter)
            best = max(best, val)
            if use_ab:
                alpha = max(alpha, val)
                if beta <= alpha:
                    break
        return best

    best = math.inf
    for col in cols:
        nxt, _ = c4_drop(board, col, "R")
        val = _c4_minimax(nxt, depth - 1, True, use_ab, alpha, beta, counter)
        best = min(best, val)
        if use_ab:
            beta = min(beta, val)
            if beta <= alpha:
                break
    return best


def connect4_ai_move(board, algorithm="alphabeta", difficulty="hard"):
    t0 = time.perf_counter()
    board = [row[:] for row in board]
    cols = c4_valid_columns(board)
    w = c4_winner(board)
    depth = C4_DEPTH.get(difficulty, 4)
    use_ab = algorithm != "minimax"

    if w or not cols:
        return {
            "game": "connect4",
            "best_move": None,
            "board": board,
            "winner": w,
            "stats": _empty_stats(algorithm, difficulty, 0, depth=depth),
        }

    if difficulty == "easy" and random.random() < 0.4:
        col = random.choice(cols)
        board, _ = c4_drop(board, col, "Y")
        ms = round((time.perf_counter() - t0) * 1000, 3)
        return {
            "game": "connect4",
            "best_move": col,
            "board": board,
            "winner": c4_winner(board),
            "stats": _empty_stats(algorithm, difficulty, 1, ms, depth, "Easy: random column"),
        }

    # Optional pure-minimax count at shallow depth for comparison
    mm_counter = [0]
    if difficulty == "hard" and use_ab:
        for col in cols[:3]:  # sample compare to keep UI snappy
            nxt, _ = c4_drop(board, col, "Y")
            _c4_minimax(nxt, min(2, depth), False, False, -math.inf, math.inf, mm_counter)

    counter = [0]
    best_col, best_score = cols[0], -math.inf
    for col in sorted(cols, key=lambda c: abs(c - C4_COLS // 2)):
        nxt, _ = c4_drop(board, col, "Y")
        score = _c4_minimax(nxt, depth - 1, False, use_ab, -math.inf, math.inf, counter)
        if score > best_score:
            best_score, best_col = score, col

    board, _ = c4_drop(board, best_col, "Y")
    ms = round((time.perf_counter() - t0) * 1000, 3)
    return {
        "game": "connect4",
        "best_move": best_col,
        "best_score": best_score,
        "board": board,
        "winner": c4_winner(board),
        "stats": {
            "algorithm": "Alpha-Beta" if use_ab else "Minimax",
            "difficulty": difficulty.title(),
            "moves_evaluated": counter[0],
            "pure_minimax_nodes": mm_counter[0] or counter[0],
            "alpha_beta_nodes": counter[0],
            "branches_pruned": max(0, (mm_counter[0] or counter[0]) - counter[0]),
            "computation_saved_pct": 0,
            "search_depth": depth,
            "thinking_ms": ms,
            "thinking_sec": round(ms / 1000, 4),
            "note": f"Depth-limited Minimax (depth={depth}) + evaluation function",
        },
    }


def connect4_human_move(board, column):
    cols = c4_valid_columns(board)
    if column not in cols:
        return {"error": "Invalid column", "board": board, "winner": c4_winner(board)}
    board, _ = c4_drop(board, column, "R")
    return {"board": board, "winner": c4_winner(board), "game": "connect4"}


# =============================================================================
# NIM  (stones; remove 1-3; last stone wins)
# =============================================================================

def nim_ai_move(stones, algorithm="alphabeta", difficulty="hard"):
    t0 = time.perf_counter()
    if stones <= 0:
        return {
            "game": "nim",
            "stones": 0,
            "best_move": 0,
            "winner": "Human",
            "stats": _empty_stats(algorithm, difficulty, 0),
        }

    use_ab = algorithm != "minimax"
    counter = [0]

    def minimax(n, maximizing, alpha, beta):
        counter[0] += 1
        if n == 0:
            # Previous player took last stone and won
            return -1 if maximizing else 1
        if maximizing:
            best = -math.inf
            for take in range(1, min(3, n) + 1):
                val = minimax(n - take, False, alpha, beta)
                best = max(best, val)
                if use_ab:
                    alpha = max(alpha, val)
                    if beta <= alpha:
                        break
            return best
        best = math.inf
        for take in range(1, min(3, n) + 1):
            val = minimax(n - take, True, alpha, beta)
            best = min(best, val)
            if use_ab:
                beta = min(beta, val)
                if beta <= alpha:
                    break
        return best

    if difficulty == "easy" and random.random() < 0.5:
        take = random.randint(1, min(3, stones))
    else:
        best_take, best_score = 1, -math.inf
        for take in range(1, min(3, stones) + 1):
            score = minimax(stones - take, False, -math.inf, math.inf)
            if score > best_score:
                best_score, best_take = score, take
        take = best_take
        if difficulty == "medium" and random.random() < 0.3:
            take = random.randint(1, min(3, stones))

    new_stones = stones - take
    winner = None
    if new_stones == 0:
        winner = "AI"
    ms = round((time.perf_counter() - t0) * 1000, 3)
    return {
        "game": "nim",
        "best_move": take,
        "stones": new_stones,
        "winner": winner,
        "stats": {
            "algorithm": "Alpha-Beta" if use_ab else "Minimax",
            "difficulty": difficulty.title(),
            "moves_evaluated": counter[0],
            "pure_minimax_nodes": counter[0],
            "alpha_beta_nodes": counter[0],
            "branches_pruned": 0,
            "computation_saved_pct": 0,
            "search_depth": stones,
            "thinking_ms": ms,
            "thinking_sec": round(ms / 1000, 4),
            "note": "State -> Actions -> Future states -> Minimax -> Best take",
        },
    }


def nim_human_move(stones, take):
    take = int(take)
    if take < 1 or take > 3 or take > stones:
        return {"error": "Invalid move", "stones": stones}
    new_stones = stones - take
    winner = "Human" if new_stones == 0 else None
    return {"game": "nim", "stones": new_stones, "take": take, "winner": winner}


# =============================================================================
# UNIFIED ARENA ENTRY
# =============================================================================

def _empty_stats(algorithm, difficulty, nodes, ms=0, depth=0, note=""):
    use_ab = algorithm != "minimax"
    return {
        "algorithm": "Alpha-Beta" if use_ab else "Minimax",
        "difficulty": str(difficulty).title(),
        "moves_evaluated": nodes,
        "pure_minimax_nodes": nodes,
        "alpha_beta_nodes": nodes,
        "branches_pruned": 0,
        "computation_saved_pct": 0,
        "search_depth": depth,
        "thinking_ms": ms,
        "thinking_sec": round(ms / 1000, 4) if ms else 0,
        "note": note,
    }


def arena_move(payload):
    """
    Unified dispatcher used by the Flask API.
    payload keys: game, board / column / stones / take, algorithm, difficulty
    """
    game = (payload.get("game") or "ttt").lower()
    algorithm = (payload.get("algorithm") or "alphabeta").lower()
    difficulty = (payload.get("difficulty") or "hard").lower()

    if game in ("ttt", "tictactoe", "tic-tac-toe"):
        board = payload.get("board", [""] * 9)
        # Support both conventions via get_ai_decision
        result = get_ai_decision(board, algorithm=algorithm, difficulty=difficulty)
        result["game"] = "ttt"
        return result

    if game in ("connect4", "connect_four", "c4"):
        board = payload.get("board") or c4_empty_board()
        if "column" in payload and payload.get("human_first"):
            # Apply human drop then AI
            human = connect4_human_move(board, int(payload["column"]))
            if human.get("error") or human.get("winner"):
                human["stats"] = _empty_stats(algorithm, difficulty, 0)
                return human
            ai = connect4_ai_move(human["board"], algorithm=algorithm, difficulty=difficulty)
            return ai
        if "column" in payload:
            return connect4_human_move(board, int(payload["column"]))
        return connect4_ai_move(board, algorithm=algorithm, difficulty=difficulty)

    if game == "nim":
        stones = int(payload.get("stones", 7))
        if "take" in payload and payload.get("human_first"):
            human = nim_human_move(stones, payload["take"])
            if human.get("error") or human.get("winner"):
                human["stats"] = _empty_stats(algorithm, difficulty, 0)
                return human
            return nim_ai_move(human["stones"], algorithm=algorithm, difficulty=difficulty)
        if "take" in payload:
            return nim_human_move(stones, payload["take"])
        return nim_ai_move(stones, algorithm=algorithm, difficulty=difficulty)

    return {"error": f"Unknown game: {game}"}
