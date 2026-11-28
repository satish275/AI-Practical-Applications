# Practical 04: Adversarial Search (Minimax with Alpha-Beta Pruning)

## 1. Syllabus Objective
> Develop a game-playing agent using minimax and alpha-beta pruning for Tic-Tac-Toe or a similar turn-based game.

---

## 2. Learning Outcomes
- Formulate two-player zero-sum deterministic games as game trees.
- Implement recursive Minimax maximizing AI utility and minimizing opponent utility.
- Implement Alpha-Beta pruning with alpha (best MAX) and beta (best MIN) cutoff thresholds.
- Quantify computational savings achieved by pruning unpromising branches.

---

## 3. Simple Explanation
In turn-based games like Tic-Tac-Toe or Chess, two players oppose each other. Minimax assumes the opponent always plays their best move. AI maximizes its own score, while assuming the opponent minimizes it. Alpha-Beta pruning skips evaluating entire branches as soon as it discovers the opponent can force a worse outcome, saving massive time.

---

## 4. Why Do We Need It?
Without pruning, game trees grow astronomically (Chess has ~10^120 states). Alpha-Beta pruning cuts tree size from O(b^d) to O(b^(d/2)), effectively doubling the search depth an AI can evaluate in the same time.

---

## 5. Real-Life Example
Automated Pricing & Negotiation Engines: In financial trading or turn-based procurement auctions, an AI agent predicts the competitor's lowest counteroffer to choose bid prices that maximize profit while guarding against undercutting.

---

## 6. Where Do We Use It?
- Chess Engines (Stockfish, Deep Blue)
- Checkers, Connect Four, and Othello Bots
- Automated Contract Bidding Systems
- Cybersecurity Defensive Attack-Defense Simulations

---

## 7. Python Libraries
| Library | Type | Purpose |
|---|---|---|
| `Standard Python` | Built-in | Recursive game-tree traversal and board array manipulation. |

---

## 8. Installation Commands
```bash
# Standard Python built-in, no external dependencies
python --version
```

---

## 9. Step-by-Step Algorithm
1. Represent board as 9-element list (indices 0..8).
2. Define utility function: Win (+10 - depth), Loss (depth - 10), Draw (0).
3. Minimax(state, depth, alpha, beta, is_maximizing):
4. If state is terminal, return utility score.
5. If Maximizing (AI 'O'): For each legal move, evaluate child recursively, update best score and alpha = max(alpha, score).
6. If beta <= alpha: Prune remaining siblings (Alpha Cutoff)! Break loop.
7. If Minimizing (Human 'X'): For each legal move, evaluate child recursively, update best score and beta = min(beta, score).
8. If beta <= alpha: Prune remaining siblings (Beta Cutoff)! Break loop.
9. Return optimal move to play.

---

## 10. Standalone Non-UI Python Program
File: `practical_04_minimax.py`
Path: `practicals/practical_04_minimax/non_ui.py`

### How to Run:
```bash
python practicals/practical_04_minimax/non_ui.py
```

---

## 11. Advantages & Limitations

### Advantages:
- Guarantees optimal play: AI is provably unbeatable in Tic-Tac-Toe.
- Alpha-Beta pruning yields identical decisions to Minimax with far fewer node evaluations.
- Up to 90%+ computational reduction in realistic game scenarios.
- Naturally accounts for the opponent's rational counter-play.

### Limitations:
- Full tree search is infeasible for complex games like Go or Chess without depth limits and heuristic evaluation functions.
- Assumes the opponent plays strictly optimally (does not exploit suboptimal human mistakes).
- Pruning effectiveness depends heavily on move ordering.

---

## 12. Model Viva Questions & Answers
### Q1: What is the Minimax principle?
**Answer:** A decision rule for minimizing the possible loss for a worst-case scenario: maximize your minimum possible payoff.

### Q2: What do alpha and beta represent in Alpha-Beta pruning?
**Answer:** Alpha is the best (highest) score that the maximizer can guarantee so far; Beta is the best (lowest) score that the minimizer can guarantee so far.

### Q3: What condition triggers an Alpha-Beta cutoff?
**Answer:** A cutoff occurs whenever beta <= alpha, meaning the opponent can force a better option elsewhere so this subtree can be ignored.

### Q4: Does Alpha-Beta pruning change the final move chosen by Minimax?
**Answer:** No, it is guaranteed to return the exact same move as standard Minimax.

### Q5: What is the time complexity of Alpha-Beta pruning with optimal move ordering?
**Answer:** O(b^(d/2)), effectively halving the effective search depth.

