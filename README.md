# AI Practical Applications

A collection of 12 runnable Artificial Intelligence practicals, with a Flask web application and standalone Python programs.

## Practicals

1. Reflex and goal based AI agent
2. BFS, DFS, and uniform cost search
3. A* grid path planning
4. Minimax with alpha beta pruning
5. Rule based expert system
6. Constraint satisfaction with map coloring
7. Bayesian inference
8. NLP support ticket classifier
9. STRIPS warehouse robot planning
10. Value iteration in a grid world
11. Propositional logic inference
12. Supervised learning model comparison

## Separate practical files

Twelve individual, terminal-runnable programs are in [standalone_practicals](standalone_practicals/README.md). They include the hospital A* delivery robot and Tic-Tac-Toe game from the supplied Practical 3 and 4 PDF.

## Interactive applications

Each practical also has its own interactive Streamlit app with a separate logic module, requirements, README, and Windows launcher. Start at [practical_apps](practical_apps/README.md) and open the practical folder you want to run.

## Run the web application

Requires Python 3.10 or newer.

```bash
python -m venv .venv
# Windows PowerShell: .venv\Scripts\Activate.ps1
# macOS/Linux: source .venv/bin/activate
python -m pip install -r requirements.txt
python app.py
```

Open http://127.0.0.1:5000 in your browser.

## Run a standalone practical

Each practical has a `non_ui.py` script and a `logic.py` implementation. For example:

```bash
python practicals/practical_01_agent/non_ui.py
python practicals/practical_02_search/non_ui.py
# Continue through practical_12_learning/non_ui.py
```

## Project layout

- `practicals/` — algorithms and standalone demonstrations for all 12 topics
- `templates/`, `static/` — Flask user interface
- `sample_data/` — sample datasets
- `output_screenshots/` — example practical output images
- `docs/` — practical documentation

## License

MIT. See [LICENSE](LICENSE).
