# Standalone AI Practicals

Each file is a separate runnable Python program. Run any practical from this folder with:

    python Practical_01_Simple_Agent.py

These examples follow the supplied AI practical list and use the hospital A* robot and Tic-Tac-Toe games described in Practical3and4pdf.

| File | Practical |
|---|---|
| Practical_01_Simple_Agent.py | Reflex cleaning agent |
| Practical_02_BFS_DFS_UCS.py | Campus route search with BFS, DFS and UCS |
| Practical_03_AStar_Hospital_Robot.py | Hospital delivery robot with three A* heuristics |
| Practical_04_TicTacToe_Minimax_AlphaBeta.py | Play Tic-Tac-Toe against Minimax or Alpha-Beta |
| Practical_05_Expert_System.py | Rule-based computer troubleshooting |
| Practical_06_Map_Coloring_CSP.py | Australia map-coloring CSP |
| Practical_07_Bayesian_Inference.py | Bayesian network inference |
| Practical_08_Spam_Text_Classifier.py | Naive Bayes message classifier |
| Practical_09_STRIPS_Warehouse_Planning.py | STRIPS-style warehouse robot planner |
| Practical_10_Value_Iteration_Gridworld.py | Grid-world value iteration |
| Practical_11_Logic_Inference.py | Propositional forward chaining |
| Practical_12_Machine_Learning_Models.py | k-NN and decision tree comparison |

All twelve standalone programs use the Python standard library and need no extra packages. The combined Flask web application has its own dependencies in requirements.txt.

    python -m pip install -r requirements.txt

For Tic-Tac-Toe, choose 1 for Minimax or 2 for Alpha-Beta pruning, then enter a free square from 1 to 9.
