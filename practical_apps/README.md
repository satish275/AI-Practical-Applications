# Twelve Interactive AI Practical Applications

Each practical is a separate Streamlit application, following the structure of the LearnBot reference: an interactive user interface, a separate logic module, its own requirements file, setup instructions, and a Windows launcher.

## Applications

| Practical | Folder | Application |
|---|---|---|
| 1 | practical_01_agent | Reflex cleaning robot |
| 2 | practical_02_search | BFS, DFS and UCS campus route explorer |
| 3 | practical_03_astar_hospital | Hospital medicine delivery robot using A* |
| 4 | practical_04_tictactoe | Interactive Tic-Tac-Toe against Minimax or Alpha-Beta |
| 5 | practical_05_expert_system | Computer troubleshooting expert system |
| 6 | practical_06_csp | Interactive Australia map-coloring CSP |
| 7 | practical_07_bayesian | Bayesian weather network with editable probabilities |
| 8 | practical_08_spam_classifier | Naive Bayes spam text classifier |
| 9 | practical_09_strips_planning | STRIPS warehouse robot planner |
| 10 | practical_10_value_iteration | Grid-world MDP value iteration |
| 11 | practical_11_logic | Forward-chaining logic inference |
| 12 | practical_12_ml_models | k-NN and decision-tree comparison |

Each folder has this layout:

    app.py              Interactive Streamlit interface
    logic.py            Practical algorithm and domain logic
    requirements.txt    App dependencies
    README.md           Instructions and explanation
    run_windows.bat     Windows installer and launcher

## Run one application

1. Install Python 3.10 or newer.
2. Open the folder for the practical you want.
3. Double-click run_windows.bat, or run these commands from that folder:

       python -m pip install -r requirements.txt
       python -m streamlit run app.py

4. Open the Local URL printed by Streamlit. Keep the terminal window open while using the app.

The first launch needs an internet connection to install Streamlit. The algorithm logic and sample data are included locally.
