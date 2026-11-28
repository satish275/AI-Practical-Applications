"""
AI Practical Laboratory - Comprehensive Practical Metadata and Educational Content
Contains exact definitions, learning objectives, real-life examples, algorithms,
viva questions, advantages, limitations, and comparison matrices for all 12 practicals.
"""

PRACTICALS_METADATA = {
    1: {
        "id": 1,
        "number_str": "Practical 01",
        "title": "Simple Reflex and Goal-Based AI Agents",
        "category": "Agents",
        "short_description": "Implement simple reflex and goal-based autonomous agents in an interactive smart room climate environment.",
        "syllabus_definition": "Set up Python environment for AI and implement a simple reflex or goal-based agent in a toy environment.",
        "learning_outcomes": [
            "Understand the fundamental architecture of intelligent agents (Sensors, Actuators, Environment, Agent Function).",
            "Differentiate between condition-action reflex behavior and goal-directed decision making.",
            "Formulate states, percepts, actions, and performance measures in a simulated environment.",
            "Evaluate when reflex agents fail due to lack of memory and when goal-based agents are required."
        ],
        "simple_explanation": "An AI agent is an entity that perceives its surrounding world through sensors and takes actions using actuators. A reflex agent acts immediately on the current sensor reading (IF condition THEN action), like an automatic thermostat. A goal-based agent has an explicit target in mind and plans actions that bring the current state closer to that target.",
        "why_needed": "Without agent modeling, software can only execute rigid pre-programmed scripts. Agent theory enables systems to respond dynamically to changing conditions and purposefully achieve desired states in unpredictable environments.",
        "real_life_example": "Animated Cleaning Robot in a Smart Hotel Room: The robot Senses dust and temperature, Thinks using reflex or goal rules, then Acts -- vacuuming dirt and adjusting AC until the room is clean and comfortable. Students watch Sense -> Think -> Act -> Clean as a live animation.",
        "where_used": [
            "Thermostats & Smart Home Climate Control (Google Nest, Ecobee)",
            "Autonomous Robotic Vacuum Cleaners (iRobot Roomba)",
            "Automated Stock Market Arbitrage Bots",
            "Industrial Factory Process Temperature Controllers"
        ],
        "libraries": [
            {"name": "Standard Python", "type": "Built-in", "purpose": "Object-oriented class structures, state evaluation, and sensor-actuator loops."}
        ],
        "installation": "# Standard Python built-in, no external dependencies required for core logic\npython --version",
        "algorithm_steps": [
            "1. Initialize the environment with initial temperature, cleanliness state, and actuators.",
            "2. Read percept from simulated sensors (Current Temperature, Dust Detected).",
            "3. If Agent Type is Reflex: Evaluate condition-action rules on current percept.",
            "4. If Agent Type is Goal-Based: Compute difference between Current State and Goal State, choosing the action that reduces this gap.",
            "5. Actuate environment (Apply action: Heat, Cool, Clean, Standby).",
            "6. Check if target goal is satisfied; if so, transition to standby mode.",
            "7. Log state transitions and repeat for subsequent time steps."
        ],
        "non_ui_file": "practical_01_agent.py",
        "non_ui_path": "practicals/practical_01_agent/non_ui.py",
        "code_functions": [
            {"name": "SmartRoom.sense()", "purpose": "Collects sensor percepts including temperature and cleanliness."},
            {"name": "SmartRoom.execute_action(action)", "purpose": "Updates physical room attributes based on agent actuation."},
            {"name": "SimpleReflexAgent.decide(percept)", "purpose": "Applies condition-action lookup rules without considering future state."},
            {"name": "GoalBasedAgent.decide(percept)", "purpose": "Evaluates distance to target goal and chooses gap-reducing action."}
        ],
        "advantages": [
            "Extremely low computational overhead and near-instant response time for reflex agents.",
            "Goal-based agents are flexible and easily adapt when the target goal changes without rewriting rules.",
            "Clear separation of concerns between environment state and agent decision logic.",
            "Modular architecture simplifies adding new sensors and actuators."
        ],
        "limitations": [
            "Reflex agents suffer from infinite loops in partially observable environments.",
            "Reflex agents cannot plan sequences of actions or handle delayed rewards.",
            "Goal-based agents require state-transition models and search overhead to plan multi-step paths."
        ],
        "comparison_title": "Simple Reflex Agent vs Goal-Based Agent",
        "comparison_headers": ["Feature", "Simple Reflex Agent", "Goal-Based Agent"],
        "comparison_rows": [
            ["Decision Basis", "Current percept only (Condition -> Action)", "Percept + Current State + Target Goal"],
            ["Internal Memory", "None (Stateless)", "Maintains state & goal representation"],
            ["Adaptability", "Rigid; needs new rules for new scenarios", "High; change goal to achieve new outcomes"],
            ["Computational Cost", "O(1) rule lookup", "O(b^d) search or delta-minimization"],
            ["Partial Observability", "Fails easily (oscillations/loops)", "Can maintain internal state belief"]
        ],
        "report_summary": {
            "aim": "To construct and analyze Simple Reflex and Goal-Based agents in a simulated smart climate room.",
            "theory": "An agent is anything that can view its environment through sensors and act upon that environment through actuators. Rational action depends on the performance measure, environment, actuators, and sensors (PEAS).",
            "requirements": "Python 3.12+, Flask web framework.",
            "result": "The reflex agent responded immediately to threshold breaches, while the goal-based agent progressively drove temperature and cleanliness to the exact requested goal target.",
            "conclusion": "Goal-based agents provide superior flexibility and long-term rationality compared to simple condition-action reflex agents."
        },
        "viva_questions": [
            {"q": "What is an AI Agent and what is the PEAS framework?", "a": "An agent perceives its environment and acts rationally. PEAS stands for Performance measure, Environment, Actuators, and Sensors."},
            {"q": "What is the key limitation of a simple reflex agent?", "a": "It operates strictly on the current percept and lacks memory, causing failure or infinite loops when the environment is partially observable."},
            {"q": "How does a goal-based agent differ from a reflex agent?", "a": "A goal-based agent evaluates actions against an explicit desirable future goal state rather than relying solely on immediate condition-action rules."},
            {"q": "What is a rational agent?", "a": "A rational agent is one that selects an action expected to maximize its performance measure based on its percept sequence and built-in knowledge."},
            {"q": "Give two real-world examples of goal-based agents.", "a": "GPS navigation routing (finding path to destination) and autonomous delivery drones (navigating to delivery drop points)."}
        ]
    },
    2: {
        "id": 2,
        "number_str": "Practical 02",
        "title": "Uninformed Search (BFS, DFS, and UCS)",
        "category": "Search",
        "short_description": "Implement Breadth-First, Depth-First, and Uniform-Cost Search on road network graphs and compare path optimality.",
        "syllabus_definition": "Implement breadth-first search, depth-first search and uniform-cost search on graph or maze problems; compare search cost and path quality.",
        "learning_outcomes": [
            "Master frontier data structures: FIFO Queue (BFS), LIFO Stack (DFS), Priority Queue (UCS).",
            "Analyze search space complexity in terms of branching factor b and depth d.",
            "Understand why BFS finds minimum hops while UCS guarantees minimum cumulative cost.",
            "Implement loop detection and visited sets to prevent infinite cycles."
        ],
        "simple_explanation": "When an AI needs to travel from city A to city G, it searches a network graph. BFS checks all cities 1 step away, then 2 steps away (broad search). DFS charges down one route as far as possible before backing up (deep search). UCS always expands whichever route currently has the lowest total travel cost (cost-conscious search).",
        "why_needed": "Finding routes in delivery logistics, airline scheduling, and network packet routing requires systematic search algorithms that avoid getting lost in circular dead ends.",
        "real_life_example": "AI Delivery Route Planner on a real city road network (BFS, DFS, UCS). Additionally includes an Animated Water Tank System where students interactively Add and Remove water (+1L / -1L), pour between tanks, observe real-time LED Signal telemetry (GREEN Target Achieved, RED High Level Alert, AMBER Flowing), and solve the 4L measurement goal automatically using Depth-Limited Search (DLS).",
        "where_used": [
            "GPS Navigation Systems & Traffic Routing",
            "Network Routing Protocols (OSPF using Dijkstra/UCS)",
            "Web Crawlers (BFS index traversal)",
            "Solving Mazes & Puzzle Solvers"
        ],
        "libraries": [
            {"name": "collections.deque", "type": "Built-in", "purpose": "High-performance O(1) FIFO Queue for BFS exploration."},
            {"name": "heapq", "type": "Built-in", "purpose": "Min-heap Priority Queue for Uniform-Cost Search ordering by path cost g(n)."}
        ],
        "installation": "# Uses built-in collections and heapq modules\npython --version",
        "algorithm_steps": [
            "1. Define graph representation with nodes and weighted directed edges.",
            "2. Initialize frontier with start node: Queue for BFS, Stack for DFS, Priority Queue for UCS.",
            "3. Maintain visited set and parent pointers for path reconstruction.",
            "4. Pop node from frontier; if goal node is reached, reconstruct path and terminate.",
            "5. For all unvisited neighbors, insert into frontier with updated path costs.",
            "6. For UCS, if an already discovered node is reached with lower cost, update priority.",
            "7. Record nodes expanded, path length, and total travel cost for comparative reporting."
        ],
        "non_ui_file": "practical_02_search.py",
        "non_ui_path": "practicals/practical_02_search/non_ui.py",
        "code_functions": [
            {"name": "bfs(graph, start, goal)", "purpose": "FIFO level-by-level search guaranteeing fewest edge hops."},
            {"name": "dfs(graph, start, goal)", "purpose": "LIFO deep path exploration with backtracking."},
            {"name": "ucs(graph, start, goal)", "purpose": "Priority queue min-heap search finding lowest cumulative edge cost."}
        ],
        "advantages": [
            "BFS is complete and always finds the optimal path when all step costs are equal.",
            "DFS has very modest memory requirements O(b*d) compared to BFS O(b^d).",
            "UCS is complete and mathematically optimal for any graph with non-negative edge costs.",
            "No domain-specific heuristic knowledge is required."
        ],
        "limitations": [
            "BFS consumes exponential memory O(b^d) storing all nodes at current depth.",
            "DFS can get stuck in infinite depth loops or find extremely suboptimal paths.",
            "UCS can explore extensively in all directions if step costs are uniformly small."
        ],
        "comparison_title": "BFS vs DFS vs UCS Search Comparison",
        "comparison_headers": ["Metric", "Breadth-First Search (BFS)", "Depth-First Search (DFS)", "Uniform-Cost Search (UCS)"],
        "comparison_rows": [
            ["Frontier Data Structure", "Queue (FIFO)", "Stack (LIFO)", "Priority Queue (Min-Heap)"],
            ["Time Complexity", "O(b^d)", "O(b^m)", "O(b^(1 + C*/epsilon))"],
            ["Space Complexity", "O(b^d) (Exponential)", "O(b * m) (Linear)", "O(b^(1 + C*/epsilon))"],
            ["Completeness", "Yes (if b is finite)", "No (fails in infinite paths)", "Yes (if step cost >= epsilon > 0)"],
            ["Optimality", "Yes (for uniform costs)", "No", "Yes (for general weighted graphs)"]
        ],
        "report_summary": {
            "aim": "To implement and contrast BFS, DFS, and UCS search strategies on a weighted road network graph.",
            "theory": "Uninformed search algorithms explore problem state spaces using only problem definitions without heuristic estimates of distance to the goal.",
            "requirements": "Python 3.12+, collections.deque, heapq.",
            "result": "UCS successfully identified the lowest cost path (12 km), BFS identified the shortest hop path (15 km), while DFS explored a deep branch with 15 km cost.",
            "conclusion": "UCS is optimal for weighted graphs, BFS is optimal for unweighted graphs, and DFS is best suited for memory-constrained deep exploration."
        },
        "viva_questions": [
            {"q": "What is the difference between BFS and DFS?", "a": "BFS explores nodes level-by-level using a FIFO queue, while DFS explores deeply along single branches using a LIFO stack before backtracking."},
            {"q": "Why does UCS guarantee an optimal path on weighted graphs?", "a": "Because UCS always expands the node with the lowest cumulative path cost g(n) first, ensuring no lower-cost alternative exists when the goal is popped."},
            {"q": "When is BFS preferred over UCS?", "a": "When all edges have equal cost (or unweighted), BFS is faster because simple FIFO queue operations are O(1) versus O(log N) heap operations in UCS."},
            {"q": "What is the space complexity of DFS versus BFS?", "a": "DFS space complexity is linear O(b*m) where m is maximum depth, whereas BFS space complexity is exponential O(b^d)."},
            {"q": "What happens if a graph contains zero or negative cost edges in UCS?", "a": "UCS can fail or loop endlessly; Bellman-Ford algorithm must be used instead for negative edge weights."}
        ]
    },
    3: {
        "id": 3,
        "number_str": "Practical 03",
        "title": "A* Heuristic Search -- AI Hospital Path Planner",
        "category": "Search",
        "short_description": "Implement A* for real-life hospital robot / ambulance path planning and evaluate Zero, Manhattan, and Euclidean heuristics.",
        "syllabus_definition": "Implement A* or heuristic search for path planning and evaluate the effect of different heuristics.",
        "learning_outcomes": [
            "Understand the evaluation function f(n) = g(n) + h(n).",
            "See that Zero heuristic makes A* behave like Uniform-Cost Search.",
            "Compute Manhattan and Euclidean estimates from hospital coordinates.",
            "Compare path cost, nodes explored, and runtime across heuristics."
        ],
        "simple_explanation": "A* combines the actual corridor cost already traveled (g) with an estimate of remaining distance to the destination (h). By always expanding the location with the lowest f = g + h, the hospital robot heads toward Emergency instead of wandering every hallway.",
        "why_needed": "In a hospital, urgent medicine delivery cannot afford blind search. Heuristics guide A* toward the Emergency Ward so fewer corridors are explored while still finding a low-cost route.",
        "real_life_example": "AI Emergency Hospital Route Planner: An autonomous delivery robot must move urgent medicine from the Pharmacy to the Emergency Ward across Pharmacy, Reception, Ward A/B, Laboratory, ICU, and Emergency corridors. Students run Find Optimal Route and Compare Heuristics (Zero / Manhattan / Euclidean) and watch the A* search process step-by-step with g, h, and f values.",
        "where_used": [
            "Hospital logistics / pharmacy delivery robots",
            "Ambulance and emergency routing assistance",
            "Google Maps pedestrian and indoor navigation",
            "Video game and warehouse robot pathfinding"
        ],
        "libraries": [
            {"name": "heapq", "type": "Built-in", "purpose": "Min-heap for Open Set priority queue ordered by f(n) = g(n) + h(n)."},
            {"name": "math", "type": "Built-in", "purpose": "Square root and Euclidean distance calculations."}
        ],
        "installation": "# Standard Python math and heapq built-in\npython --version",
        "algorithm_steps": [
            "1. Load hospital graph and location coordinates for heuristic estimates.",
            "2. Initialize Open Set with start (Pharmacy) where g=0 and f=h(start).",
            "3. Pop the location n with minimum f(n) from the Open Set.",
            "4. If n is Emergency (goal), reconstruct the corridor path via parents and stop.",
            "5. Move n to Closed Set; for each neighboring ward/corridor edge with cost w:",
            "6. Compute tentative_g = g(n) + w; if improved, update parent, g, h, f and push to Open Set.",
            "7. Heuristics: Zero h=0; Manhattan |dx|+|dy|; Euclidean sqrt(dx^2+dy^2).",
            "8. Compare all three heuristics: path cost, nodes explored, and execution time."
        ],
        "non_ui_file": "practical_03_astar.py",
        "non_ui_path": "practicals/practical_03_astar/non_ui.py",
        "code_functions": [
            {"name": "heuristic_manhattan / heuristic_euclidean / heuristic_zero", "purpose": "Estimate remaining distance from coordinates."},
            {"name": "a_star_hospital(start, goal, heuristic)", "purpose": "Graph A* on the hospital map with step-by-step g/h/f logging."},
            {"name": "compare_heuristics(start, goal)", "purpose": "Runs Zero, Manhattan, and Euclidean A* and builds comparison bars."}
        ],
        "advantages": [
            "Guaranteed optimal path if the heuristic is admissible (never overestimates).",
            "Significantly fewer nodes explored compared to Dijkstra or BFS.",
            "Flexibility to balance speed and accuracy by tuning the heuristic function.",
            "Optimally efficient: No other optimal algorithm expands fewer nodes for a given heuristic."
        ],
        "limitations": [
            "High memory consumption: Keeps all open nodes in memory (O(b^d)).",
            "Performance degrades if the heuristic is poorly informed or overestimating.",
            "Can be slow on massive maps without hierarchical or jump-point optimizations."
        ],
        "comparison_title": "A* Search vs Uninformed Search",
        "comparison_headers": ["Feature", "A* (Manhattan)", "A* (Euclidean)", "Dijkstra / Zero Heuristic (h=0)"],
        "comparison_rows": [
            ["Evaluation Function", "f(n) = g(n) + (|dx| + |dy|)", "f(n) = g(n) + sqrt(dx^2 + dy^2)", "f(n) = g(n) + 0"],
            ["Exploration Direction", "Targeted ellipse toward goal", "Targeted straight-line beam", "Radial circle in all directions"],
            ["Nodes Explored", "Lowest (Most focused)", "Low", "Highest (Explores blindly)"],
            ["Admissibility (Grid)", "Admissible (4-way grid)", "Admissible", "Admissible (trivial)"],
            ["Path Optimality", "Optimal", "Optimal", "Optimal"]
        ],
        "report_summary": {
            "aim": "To implement A* algorithm on a 2D obstacle grid and evaluate performance across Manhattan and Euclidean heuristics.",
            "theory": "A* search evaluates nodes by combining g(n), the cost to reach node n, and h(n), the estimated cost to get from n to the goal: f(n) = g(n) + h(n).",
            "requirements": "Python 3.12+, heapq, math.",
            "result": "Both heuristics successfully discovered the optimal 14-step path. Manhattan distance expanded fewer nodes (53) due to closer alignment with 4-directional grid topology.",
            "conclusion": "A* with an admissible heuristic guarantees optimal solutions while dramatically reducing search effort compared to uninformed algorithms."
        },
        "viva_questions": [
            {"q": "What is the formula for the A* evaluation function?", "a": "f(n) = g(n) + h(n), where g(n) is the cost from start to node n, and h(n) is the estimated cost from n to goal."},
            {"q": "What makes a heuristic 'admissible'?", "a": "A heuristic is admissible if it never overestimates the true cost to reach the goal (i.e., h(n) <= h*(n) for all n)."},
            {"q": "What happens if h(n) = 0 for all nodes in A*?", "a": "The algorithm reduces exactly to Dijkstra's Algorithm (Uniform-Cost Search)."},
            {"q": "Why is Manhattan distance better than Euclidean distance for 4-way grid navigation?", "a": "Because diagonal motion is disallowed; Manhattan distance reflects the true minimum number of steps required, making it tighter and more informative."},
            {"q": "What is the Open Set and Closed Set in A*?", "a": "Open Set stores discovered nodes waiting to be evaluated; Closed Set stores nodes that have already been expanded."}
        ]
    },
    4: {
        "id": 4,
        "number_str": "Practical 04",
        "title": "AI Game Arena -- Minimax & Alpha-Beta Pruning",
        "category": "Game AI",
        "short_description": "Play Tic-Tac-Toe, Connect Four, and Nim against an AI agent using Minimax and Alpha-Beta with difficulty levels and performance stats.",
        "syllabus_definition": "Develop a game-playing agent using minimax and alpha-beta pruning for Tic-Tac-Toe or a similar turn-based game.",
        "learning_outcomes": [
            "Formulate turn-based zero-sum games as searchable game trees.",
            "Implement Minimax and Alpha-Beta pruning and compare nodes evaluated.",
            "Apply depth-limited Minimax with an evaluation function (Connect Four).",
            "Trace state -> actions -> future states -> best action (Nim) and use Easy/Medium/Hard difficulty."
        ],
        "simple_explanation": "The AI Game Arena lets students play three games against an agent. Minimax assumes the opponent always plays optimally. Alpha-Beta pruning skips branches that cannot change the decision. Connect Four needs depth limits plus an evaluation function because its tree is much larger than Tic-Tac-Toe.",
        "why_needed": "Without pruning and depth limits, game trees explode. Students must see how algorithm choice and search depth change both strength and speed -- exactly what real game AIs tune.",
        "real_life_example": "AI Game Arena: Students select Tic-Tac-Toe (full tree), Connect Four (depth-limited Minimax + evaluation for center / threats), or Nim (simple stone pile). After each AI move, an analysis panel shows algorithm, difficulty, nodes evaluated, depth, and thinking time -- turning a game into a measurable AI practical.",
        "where_used": [
            "Chess / Connect Four / Othello game engines",
            "Competitive game bots and esports AI",
            "Automated bidding / negotiation agents",
            "Teaching adversarial search in AI labs"
        ],
        "libraries": [
            {"name": "Standard Python", "type": "Built-in", "purpose": "Recursive game-tree traversal and board array manipulation."}
        ],
        "installation": "# Standard Python built-in, no external dependencies\npython --version",
        "algorithm_steps": [
            "1. Choose a game in the AI Game Arena (Tic-Tac-Toe / Connect Four / Nim).",
            "2. Select algorithm (Minimax or Alpha-Beta) and difficulty (Easy / Medium / Hard).",
            "3. Human plays a legal move; AI searches the game tree for the best reply.",
            "4. Tic-Tac-Toe: full-depth search; AI=X, Human=O.",
            "5. Connect Four: depth-limited search + evaluation (4-in-row, 3-in-row, center, blocks).",
            "6. Nim: expand take-1/2/3 actions from the current stone count; last stone wins.",
            "7. Show AI Performance panel: nodes, depth, thinking time, result.",
            "8. Restart Game clears board/state; Game Selection returns to the arena hub."
        ],
        "non_ui_file": "practical_04_minimax.py",
        "non_ui_path": "practicals/practical_04_minimax/non_ui.py",
        "code_functions": [
            {"name": "get_ai_decision / ttt_ai_move", "purpose": "Tic-Tac-Toe Minimax / Alpha-Beta with difficulty."},
            {"name": "connect4_ai_move", "purpose": "Depth-limited Connect Four AI with evaluation function."},
            {"name": "nim_ai_move", "purpose": "Nim pile search choosing best take of 1-3 stones."},
            {"name": "arena_move", "purpose": "Unified dispatcher for the Flask AI Game Arena API."}
        ],
        "advantages": [
            "Guarantees optimal play: AI is provably unbeatable in Tic-Tac-Toe.",
            "Alpha-Beta pruning yields identical decisions to Minimax with far fewer node evaluations.",
            "Up to 90%+ computational reduction in realistic game scenarios.",
            "Naturally accounts for the opponent's rational counter-play."
        ],
        "limitations": [
            "Full tree search is infeasible for complex games like Go or Chess without depth limits and heuristic evaluation functions.",
            "Assumes the opponent plays strictly optimally (does not exploit suboptimal human mistakes).",
            "Pruning effectiveness depends heavily on move ordering."
        ],
        "comparison_title": "Pure Minimax vs Minimax with Alpha-Beta Pruning",
        "comparison_headers": ["Attribute", "Pure Minimax", "Minimax + Alpha-Beta Pruning"],
        "comparison_rows": [
            ["Search Space Explored", "Exhaustive (All legal branches)", "Pruned (Subtrees pruned when beta <= alpha)"],
            ["Time Complexity (Worst)", "O(b^d)", "O(b^d) (worst move ordering)"],
            ["Time Complexity (Best)", "O(b^d)", "O(b^(d/2)) (optimal move ordering)"],
            ["Decision Quality", "Optimal", "Identical Optimal Decision"],
            ["Nodes Evaluated (Move 1)", "~55,000 states", "~2,400 states (>95% savings)"]
        ],
        "report_summary": {
            "aim": "To construct an adversarial game agent using Minimax with Alpha-Beta pruning for Tic-Tac-Toe.",
            "theory": "In two-player zero-sum games, Minimax computes the minimax value of each state. Alpha-Beta pruning eliminates branches that cannot influence the final decision.",
            "requirements": "Python 3.12+, math.",
            "result": "The agent achieved unbeatable performance (only wins or draws). Alpha-Beta pruning reduced evaluations from 55,504 to 2,458 nodes (95.6% reduction).",
            "conclusion": "Alpha-Beta pruning achieves identical optimal play to Minimax while exponentially cutting computation."
        },
        "viva_questions": [
            {"q": "What is the Minimax principle?", "a": "A decision rule for minimizing the possible loss for a worst-case scenario: maximize your minimum possible payoff."},
            {"q": "What do alpha and beta represent in Alpha-Beta pruning?", "a": "Alpha is the best (highest) score that the maximizer can guarantee so far; Beta is the best (lowest) score that the minimizer can guarantee so far."},
            {"q": "What condition triggers an Alpha-Beta cutoff?", "a": "A cutoff occurs whenever beta <= alpha, meaning the opponent can force a better option elsewhere so this subtree can be ignored."},
            {"q": "Does Alpha-Beta pruning change the final move chosen by Minimax?", "a": "No, it is guaranteed to return the exact same move as standard Minimax."},
            {"q": "What is the time complexity of Alpha-Beta pruning with optimal move ordering?", "a": "O(b^(d/2)), effectively halving the effective search depth."}
        ]
    },
    5: {
        "id": 5,
        "number_str": "Practical 05",
        "title": "AI Decision Arena -- Rule-Based Expert Systems",
        "category": "Knowledge Representation",
        "short_description": "Three real-life rule-based advisors: Loan Eligibility, Traffic Signal Decision, and Machine Maintenance (Industry 4.0).",
        "syllabus_definition": "Build a small rule-based expert system or logic inference engine for a diagnosis or advisory problem.",
        "learning_outcomes": [
            "Understand the components of an Expert System: Working Memory, Rule Base, and Inference Engine.",
            "Implement Forward Chaining (data-driven reasoning from facts to conclusions).",
            "Format domain knowledge into declarative IF-THEN production rules.",
            "Generate actionable recommendations and certainty factors for diagnostic reports."
        ],
        "simple_explanation": "An expert system mimics the decision-making ability of a human specialist. It stores facts known about a problem (like 'computer won't boot' and 'beeping sounds') and checks a knowledge base of expert IF-THEN rules. When the conditions of a rule match the observed facts, the rule fires and produces an expert diagnosis with step-by-step repair instructions.",
        "why_needed": "Human experts are expensive, scarce, and prone to fatigue. An expert system captures specialized institutional knowledge so technicians and help desks can diagnose problems quickly and consistently.",
        "real_life_example": "AI Decision Arena: (1) Loan Eligibility Advisor scores income, credit, employment, and loan size with explainable IF-THEN rules and fairness notes. (2) Traffic Signal Decision System chooses GREEN/RED from lane densities and emergency priority. (3) Machine Maintenance Decision System gauges temperature, vibration, and production to recommend Industry 4.0 actions.",
        "where_used": [
            "Computer Hardware & Network Fault Diagnostics",
            "Industrial Machine Predictive Maintenance Advisories",
            "Banking Credit & Loan Eligibility Screening",
            "Automotive Engine Fault Code Scanners (OBD-II)"
        ],
        "libraries": [
            {"name": "Standard Python", "type": "Built-in", "purpose": "Declarative dictionaries, sets, and forward chaining rule evaluation."}
        ],
        "installation": "# Standard Python built-in, no external libraries required\npython --version",
        "algorithm_steps": [
            "1. Define the Working Memory containing user-asserted observational facts (symptoms).",
            "2. Define the Rule Base consisting of production rules: IF (Antecedents) THEN (Consequent / Diagnosis).",
            "3. Initialize Fired Rules registry to avoid redundant firings.",
            "4. Match Phase: Iterate over each rule and check if all antecedents exist in Working Memory.",
            "5. Conflict Resolution: Select matching rules based on specificity and priority.",
            "6. Execution Phase: Fire matching rules, derive diagnostic conclusions, and assert recommended corrective actions.",
            "7. Compile comprehensive report displaying matched symptoms, triggered rules, and step-by-step remedies."
        ],
        "non_ui_file": "practical_05_expert_system.py",
        "non_ui_path": "practicals/practical_05_expert_system/non_ui.py",
        "code_functions": [
            {"name": "forward_chaining(facts, rules)", "purpose": "Matches asserted facts against rule conditions and collects triggered diagnoses."},
            {"name": "run_inference_engine(symptoms)", "purpose": "Web API wrapper returning fired rules, severity levels, and repair guides."}
        ],
        "advantages": [
            "High transparency: Every decision can be explained by showing which rules fired and why.",
            "Separation of domain knowledge (rules) from execution engine (inference algorithm).",
            "Easy to maintain: Adding new expert knowledge requires adding new rules without changing code.",
            "Delivers consistent expert recommendations 24/7."
        ],
        "limitations": [
            "Cannot learn automatically from raw data; relies entirely on manual rule formulation.",
            "Rule conflicts and combinatorial explosion occur when rule bases exceed hundreds of rules.",
            "Brittle when faced with novel situations outside the pre-programmed knowledge base."
        ],
        "comparison_title": "Rule-Based Expert System vs Procedural Program",
        "comparison_headers": ["Feature", "Rule-Based Expert System", "Standard Procedural Program (Hardcoded IFs)"],
        "comparison_rows": [
            ["Knowledge Representation", "Declarative rules stored separately in knowledge base", "Procedural code interwoven with application logic"],
            ["Inference Mechanism", "Forward / Backward Chaining inference engine", "Sequential instruction flow (top to bottom)"],
            ["Modifiability", "Add or modify rules without altering core engine", "Modifying logic requires editing code and retesting"],
            ["Explainability", "Built-in audit trail: lists fired rules and reasons", "Requires custom logging at every branching point"],
            ["Domain", "Diagnostic advisory, symbolic reasoning", "Calculations, algorithms, UI handling"]
        ],
        "report_summary": {
            "aim": "To design and implement a forward-chaining rule-based expert system for computer hardware and network diagnostics.",
            "theory": "Expert systems represent domain knowledge as production rules (IF condition THEN action) and use an inference engine to deduce conclusions from asserted facts.",
            "requirements": "Python 3.12+.",
            "result": "The expert system successfully matched symptom patterns (such as ping success with DNS browser errors) to fire Rule #5 with 98% certainty and provided step-by-step remediation.",
            "conclusion": "Rule-based expert systems provide transparent, auditable decision-making for diagnostic domains."
        },
        "viva_questions": [
            {"q": "What are the three core components of an Expert System?", "a": "1. Knowledge Base (rules and facts), 2. Working Memory (active state/inputs), 3. Inference Engine (reasoning mechanism)."},
            {"q": "What is Forward Chaining?", "a": "A data-driven reasoning strategy that starts with known facts and applies rules to deduce new facts or final conclusions."},
            {"q": "How does Backward Chaining differ from Forward Chaining?", "a": "Backward chaining is goal-driven; it starts with a hypothesis and works backward to find supporting facts in memory."},
            {"q": "What is conflict resolution in rule-based systems?", "a": "The strategy used by the inference engine to decide which rule to fire when multiple rules have their conditions satisfied simultaneously."},
            {"q": "Why are expert systems considered 'explainable AI'?", "a": "Because the system can provide a clear audit trail of exactly which rules fired and which facts satisfied their conditions."}
        ]
    },
    6: {
        "id": 6,
        "number_str": "Practical 06",
        "title": "AI Exam Timetable Generator (CSP)",
        "category": "CSP",
        "short_description": "Generate a university exam timetable with CSP backtracking, consistency checking, room/student constraints, and a solving-process trace.",
        "syllabus_definition": "Solve a constraint satisfaction problem such as map coloring, Sudoku or N-Queens using backtracking and consistency checking.",
        "learning_outcomes": [
            "Formulate problems formally as Variables (X), Domains (D), and Constraints (C).",
            "Implement Backtracking Search for constraint satisfaction.",
            "Apply the Minimum Remaining Values (MRV) heuristic to guide variable selection.",
            "Implement Forward Checking and consistency checks to prune invalid branches early."
        ],
        "simple_explanation": "A Constraint Satisfaction Problem (CSP) involves finding values for a group of variables subject to specific rules or restrictions. In map coloring, each territory is a variable, the colors (Red, Green, Blue) are the domain, and the constraint is that neighboring territories cannot have the same color. Backtracking systematically tries colors, backing up whenever a conflict occurs.",
        "why_needed": "Standard brute-force trial has an astronomical search space ($3^7 = 2,187$ for 7 regions, $9^{81}$ for Sudoku). CSP heuristics prune impossible color combinations immediately, solving problems in a few steps.",
        "real_life_example": "AI Exam Timetable Generator: Subjects (AI, ML, DBMS, Networks, Python, Data Science) are variables; domains are Day+Time+Room; constraints enforce no room conflict, no student-group clash, room capacity, one assignment per subject, and max exams per day. The UI shows the generated timetable, CSP statistics, and a backtracking ASSIGN/REJECT/BACKTRACK trace.",
        "where_used": [
            "University Course & Exam Timetable Scheduling",
            "Airline Crew & Flight Scheduling",
            "Radio Frequency & Mobile Cell Tower Channel Assignment",
            "Sudoku, Crossword, and Logic Puzzle Solvers"
        ],
        "libraries": [
            {"name": "Standard Python", "type": "Built-in", "purpose": "Recursive backtracking, domain dictionaries, and adjacency validation."}
        ],
        "installation": "# Standard Python built-in, no external dependencies\npython --version",
        "algorithm_steps": [
            "1. Define Variables: Regions {WA, NT, SA, Q, NSW, V, T}.",
            "2. Define Domains: Colors {Red, Green, Blue}.",
            "3. Define Constraints: For all adjacent regions (u, v), Color(u) != Color(v).",
            "4. Select unassigned variable using MRV (Minimum Remaining Values heuristic).",
            "5. Iterate through values in domain; check consistency with current assignments.",
            "6. If consistent, assign color and apply Forward Checking to reduce neighbor domains.",
            "7. Recurse to next unassigned variable.",
            "8. If dead end (domain wipeout), backtrack: undo assignment and restore neighbor domains.",
            "9. Terminate when all variables are successfully assigned."
        ],
        "non_ui_file": "practical_06_csp.py",
        "non_ui_path": "practicals/practical_06_csp/non_ui.py",
        "code_functions": [
            {"name": "is_consistent(var, color, assignment, graph)", "purpose": "Verifies that no adjacent neighbor has the candidate color."},
            {"name": "solve_map_coloring(variables, domains, graph)", "purpose": "Executes backtracking search with MRV heuristic and forward checking."},
            {"name": "solve_n_queens(n)", "purpose": "Alternative CSP solver placing non-attacking queens on an NxN chessboard."}
        ],
        "advantages": [
            "Standardized formulation: Once modeled as a CSP, generic solvers can solve the problem.",
            "Domain reduction and consistency checking drastically reduce the search tree.",
            "MRV heuristic dramatically cuts down backtracking steps.",
            "Guarantees that any returned solution satisfies all specified constraints."
        ],
        "limitations": [
            "Worst-case time complexity is NP-complete (exponential in number of variables).",
            "Defining complex non-binary or global constraints can be challenging.",
            "Can still require extensive backtracking if constraints are overly tight or unsatisfiable."
        ],
        "comparison_title": "Backtracking vs Forward Checking vs Arc Consistency (AC-3)",
        "comparison_headers": ["Algorithm Feature", "Simple Backtracking", "Backtracking + Forward Checking", "Backtracking + AC-3"],
        "comparison_rows": [
            ["Consistency Level", "Checks constraints only after assignment", "Prunes direct neighbors' domains after assignment", "Propagates constraints across all arcs globally"],
            ["Detection of Conflicts", "Late (discovers at next assignment)", "Early (detects immediate domain wipeout)", "Earliest (detects multi-hop conflicts)"],
            ["Overhead per Step", "Very Low", "Low", "Moderate (arc queue processing)"],
            ["Total Backtracks", "High", "Low", "Lowest"],
            ["Suitability", "Small toy problems", "General scheduling & map coloring", "Hard Sudoku & large logistics problems"]
        ],
        "report_summary": {
            "aim": "To model and solve the Australia Map Coloring and N-Queens constraint satisfaction problems using Backtracking and Forward Checking.",
            "theory": "A CSP consists of variables, domains of values, and constraints specifying allowable combinations of assignments.",
            "requirements": "Python 3.12+.",
            "result": "The backtracking solver successfully colored all 7 Australian territories using 3 colors with 0 backtracks thanks to the MRV heuristic, satisfying all adjacency constraints.",
            "conclusion": "MRV and forward checking transform brute-force combinatorial search into an efficient, structured problem-solving method."
        },
        "viva_questions": [
            {"q": "What are the three components of a Constraint Satisfaction Problem?", "a": "Variables (X), Domains (D), and Constraints (C)."},
            {"q": "What is the Minimum Remaining Values (MRV) heuristic?", "a": "It chooses the unassigned variable that has the fewest legal values remaining in its domain (also called the 'most constrained variable' heuristic)."},
            {"q": "What is Forward Checking in CSP?", "a": "Whenever a variable is assigned a value, Forward Checking removes conflicting values from the domains of all unassigned neighboring variables."},
            {"q": "What is Arc Consistency (AC-3)?", "a": "A condition where for every value in variable Xi's domain, there exists at least one legal value in neighboring variable Xj's domain satisfying the binary constraint."},
            {"q": "Why is Map Coloring an NP-complete problem?", "a": "Determining whether a planar graph can be colored with 3 colors (3-Colorability) is a classic NP-complete problem."}
        ]
    },
    7: {
        "id": 7,
        "number_str": "Practical 07",
        "title": "Bayesian Network and Probabilistic Inference",
        "category": "Probability",
        "short_description": "Develop a Health Risk Prediction System using a Bayesian Network and perform probabilistic inference in Python.",
        "syllabus_definition": "Model a simple Bayesian network or probabilistic classifier for prediction or diagnosis and perform inference using a suitable Python library.",
        "learning_outcomes": [
            "Construct a DAG of health-risk factors linked to a target Health Risk node.",
            "Encode Conditional Probability Tables (CPTs) for P(Health Risk | parents).",
            "Perform probabilistic inference: compute P(High Risk | Evidence) and P(Low Risk | Evidence).",
            "Demonstrate what-if analysis by changing evidence and observing posterior updates."
        ],
        "simple_explanation": "Instead of a Yes/No diagnosis, a Bayesian Network returns probabilities. Given smoking, low exercise, high blood pressure, high cholesterol, and family history, the network may estimate High Risk ~= 82% and Low Risk ~= 18%. Changing evidence (e.g., quit smoking, exercise more) updates those probabilities -- that update is called inference.",
        "why_needed": "Real health and industrial decisions are uncertain. Probabilistic models quantify risk under incomplete information instead of forcing a brittle True/False answer.",
        "real_life_example": "Educational Health Risk Analyzer: a user enters age group, smoking, exercise, blood pressure, cholesterol, family history, and chest-pain indicator. The Bayesian Network returns High Risk / Low Risk percentages with an inference report. An optional Industry 4.0 mode predicts machine failure risk from temperature, vibration, pressure, load, and age.",
        "where_used": [
            "Educational health-risk screening demos (not clinical diagnosis)",
            "Industrial predictive maintenance (Industry 4.0)",
            "Spam filters and fraud scoring under uncertainty",
            "Weather / sensor fusion advisory systems"
        ],
        "libraries": [
            {"name": "scikit-learn (BernoulliNB)", "type": "External", "purpose": "Optional Naive Bayes classifier baseline for probabilistic prediction."},
            {"name": "numpy", "type": "External", "purpose": "Numeric arrays for features and probability calculations."}
        ],
        "installation": "pip install scikit-learn numpy",
        "algorithm_steps": [
            "1. Define evidence variables: Age, Smoking, Exercise, Blood Pressure, Cholesterol, Family History, Chest Pain.",
            "2. Define target query variable: Health Risk ∈ {High, Low}.",
            "3. Build the DAG: Smoking -> BP / Cholesterol -> Health Risk; Exercise, Family History, Age, Chest Pain -> Health Risk.",
            "4. Specify CPT entries P(Health Risk = High | parent configuration).",
            "5. Assert user evidence (all parents observed in the demo UI).",
            "6. Perform inference: posterior = CPT value for that parent assignment.",
            "7. Report P(High Risk | Evidence) and P(Low Risk | Evidence) with percentages.",
            "8. What-if: change evidence and re-infer to show how posteriors update."
        ],
        "non_ui_file": "practical_07_bayesian.py",
        "non_ui_path": "practicals/practical_07_bayesian/non_ui.py",
        "code_functions": [
            {"name": "analyze_health_risk(data)", "purpose": "Infers P(High/Low Risk | health evidence) from the educational CPT."},
            {"name": "analyze_machine_failure(data)", "purpose": "Industry 4.0 alternative: P(Failure Risk | sensor evidence)."},
            {"name": "bayesian_arena(payload)", "purpose": "UI dispatcher for health / machine / legacy weather modes."},
            {"name": "infer_probabilities(evidence)", "purpose": "Legacy weather network exact inference by enumeration."}
        ],
        "advantages": [
            "Outputs calibrated probabilities instead of brittle Yes/No labels.",
            "Transparent DAG + CPT structure students can explain in viva.",
            "What-if analysis shows that changing evidence changes the posterior.",
            "Same inference idea transfers to industry (machine failure) scenarios."
        ],
        "limitations": [
            "Educational CPTs are illustrative -- not clinical or certified medical models.",
            "Exact inference grows expensive on large, densely connected networks.",
            "CPT quality depends on expert knowledge or data; poor tables yield poor posteriors."
        ],
        "comparison_title": "Bayesian Network vs Traditional Rule-Based Reasoning",
        "comparison_headers": ["Feature", "Bayesian Network Reasoning", "Traditional Rule-Based Systems"],
        "comparison_rows": [
            ["Uncertainty Handling", "Probability posteriors (e.g., 82.4% High Risk)", "Binary Yes/No or heuristic certainty factors"],
            ["Reasoning Direction", "Causal and diagnostic inference via the DAG", "Usually one-way IF-THEN chaining"],
            ["Knowledge Representation", "DAG + Conditional Probability Tables", "Production rules"],
            ["What-If Analysis", "Re-infer under new evidence naturally", "Requires new rule paths"],
            ["Explainability", "Evidence list + P(Query|Evidence) report", "Fired rules list only"]
        ],
        "report_summary": {
            "aim": "To develop a Health Risk Prediction System using a Bayesian Network and perform probabilistic inference in Python.",
            "theory": "Bayesian networks compactly encode joint distributions via a DAG and CPTs. Inference computes P(Query | Evidence).",
            "requirements": "Python 3.12+, Flask (UI), scikit-learn, numpy.",
            "result": "Demo evidence (40-60, smoking, low exercise, high BP/cholesterol, family history) yielded High Risk ~= 82% and Low Risk ~= 18%. What-if lifestyle improvements reduced estimated risk substantially.",
            "conclusion": "Bayesian networks provide auditable probabilistic reasoning under uncertainty and are suitable for educational risk-prediction demonstrations (not medical diagnosis)."
        },
        "viva_questions": [
            {"q": "State Bayes' Theorem and define each term.", "a": "P(A|B) = [P(B|A) * P(A)] / P(B), where P(A|B) is posterior, P(B|A) is likelihood, P(A) is prior, and P(B) is marginal evidence."},
            {"q": "What is a Conditional Probability Table (CPT)?", "a": "A table specifying the probability distribution of a node given each combination of values of its parent nodes in a Bayesian network."},
            {"q": "What does P(Health Risk | Evidence) mean in this practical?", "a": "It is the posterior probability of high/low health risk after observing the entered evidence variables (smoking, BP, etc.)."},
            {"q": "Why should this system not be called a medical diagnosis tool?", "a": "Because the CPTs are educational illustrations; clinical diagnosis requires validated medical models, licensed practitioners, and regulated data."},
            {"q": "How does what-if analysis demonstrate inference?", "a": "Changing evidence and re-computing the posterior shows that Bayesian inference updates beliefs when observations change."}
        ]
    },
    8: {
        "id": 8,
        "number_str": "Practical 08",
        "title": "AI IT Helpdesk Ticket Classification & Priority Analysis",
        "category": "Applied NLP",
        "short_description": "Develop an AI-based IT helpdesk ticket classification and priority analysis system using NLP and ML, with explainability and ethical considerations.",
        "syllabus_definition": "Develop a mini AI application such as text classification, chatbot prototype or perception demo and report on ethics and explainability considerations.",
        "learning_outcomes": [
            "Build an NLP pipeline: text cleaning -> TF-IDF -> Logistic Regression classifier.",
            "Predict ticket category, priority, and routing department with confidence scores.",
            "Explain predictions using influential TF-IDF terms (why this class?).",
            "Apply ethics: privacy/PII redaction, bias awareness, false-prediction risk, human-in-the-loop correction."
        ],
        "simple_explanation": "Staff type an IT complaint (Wi-Fi, printer, software install, database down). The AI classifies the ticket (Network / Printer / Software / Server / Account), assigns priority, routes it to a department, shows confidence bars, and explains which words drove the decision. Humans can correct wrong labels.",
        "why_needed": "Hundreds of IT tickets arrive daily. Manual triage is slow. AI speeds routing but must remain explainable, privacy-aware, and open to human override.",
        "real_life_example": "AI IT Helpdesk Analyzer: 'My laptop is not connecting to the office Wi-Fi' -> Network Issue, Medium priority, IT Network Team, ~94% confidence, with detected terms Wi-Fi / connecting / laptop. Critical text like 'production database is down' routes to IT Infrastructure at Critical priority.",
        "where_used": [
            "University / corporate IT helpdesk triage",
            "Zendesk / Freshdesk style ticket routing",
            "NOC incident classification",
            "Human-in-the-loop support operations"
        ],
        "libraries": [
            {"name": "scikit-learn (TfidfVectorizer, LogisticRegression)", "type": "External", "purpose": "TF-IDF features and multi-class ticket classification with predict_proba."},
            {"name": "re", "type": "Built-in", "purpose": "PII redaction (email, phone, card, employee IDs)."}
        ],
        "installation": "pip install scikit-learn",
        "algorithm_steps": [
            "1. Collect labelled IT tickets across Network, Printer, Software, Server, Account, Other.",
            "2. Clean text and redact PII with regular expressions.",
            "3. Vectorize with TF-IDF (unigrams + bigrams).",
            "4. Train Logistic Regression multi-class classifier.",
            "5. Predict category + class probability breakdown (confidence).",
            "6. Infer priority/department from category + critical keywords.",
            "7. Explain: show top TF-IDF terms present in the ticket.",
            "8. Ethics + Correct AI feedback (human-in-the-loop)."
        ],
        "non_ui_file": "practical_08_mini_ai.py",
        "non_ui_path": "practicals/practical_08_mini_ai/non_ui.py",
        "code_functions": [
            {"name": "sanitize_pii(text)", "purpose": "Redacts emails, phones, cards, and EMP-IDs before ML."},
            {"name": "analyze_helpdesk_ticket(ticket_text)", "purpose": "Classifies ticket, priority, department, explainability, ethics."},
            {"name": "submit_correction(...)", "purpose": "Records human-in-the-loop category corrections."},
            {"name": "ethics_report()", "purpose": "Returns Privacy / Bias / False Prediction / Oversight guidance."}
        ],
        "advantages": [
            "End-to-end mini AI app matching syllabus: NLP + UI + explainability + ethics.",
            "Confidence bars show full class distribution, not a single opaque label.",
            "Human Correct AI button demonstrates responsible oversight.",
            "Priority routing makes the demo feel like a real helpdesk product."
        ],
        "limitations": [
            "TF-IDF ignores deep context; ambiguous phrases (e.g. server-room printer) can misclassify.",
            "English training examples only -- other languages need human review.",
            "Feedback is stored in-memory for the demo; production needs durable retraining pipelines."
        ],
        "comparison_title": "Automated Ticket Triage vs Manual Helpdesk Sorting",
        "comparison_headers": ["Dimension", "AI Helpdesk Classifier", "Manual Sorting"],
        "comparison_rows": [
            ["Speed", "Milliseconds per ticket", "Minutes of human reading"],
            ["Explainability", "Shows contributing words + confidence", "Tribal knowledge / experience"],
            ["Consistency", "Same rules for every ticket", "Varies by agent"],
            ["Ethics Controls", "PII redaction + human override", "Policy-dependent"],
            ["Error Handling", "Correct AI feedback loop", "Reassign after mistakes"]
        ],
        "report_summary": {
            "aim": "To develop an AI-based IT helpdesk ticket classification and priority analysis system using NLP/ML with explainability and ethics.",
            "theory": "TF-IDF represents tickets as weighted term vectors; Logistic Regression estimates P(category|text). Responsible AI adds privacy, bias awareness, and human oversight.",
            "requirements": "Python 3.12+, Flask, scikit-learn.",
            "result": "Sample Wi-Fi tickets classified as Network with high confidence; production-database outages as Server/Critical; software installs as Software/Low -- each with term-level explanations.",
            "conclusion": "A mini AI application can triage IT tickets usefully when paired with explainability, confidence, and human-in-the-loop correction."
        },
        "viva_questions": [
            {"q": "What does TF-IDF stand for and what does it measure?", "a": "Term Frequency-Inverse Document Frequency; importance of a term in a document relative to the corpus."},
            {"q": "Why show explainability words, not only the predicted label?", "a": "So users understand why the model chose a category and can trust or challenge the decision."},
            {"q": "What is human-in-the-loop in this practical?", "a": "Staff can submit a Correct AI feedback when the predicted category is wrong; AI assists, humans finalize."},
            {"q": "Give one false-prediction risk example.", "a": "'The server room printer is not working' may be misclassified as Server because of the word server."},
            {"q": "Why redact PII before classification?", "a": "Helpdesk text may contain emails, IDs, and phones; minimizing exposure supports privacy and responsible AI."}
        ]
    },
    9: {
        "id": 9,
        "number_str": "Practical 09",
        "title": "AI Warehouse Robot Planner (STRIPS + Goal-Stack)",
        "category": "Planning",
        "short_description": "Develop an AI-based warehouse robot planner using STRIPS and goal-stack planning with a web UI: configure grid, generate plan, execute cell-by-cell.",
        "syllabus_definition": "Implement a simple planning problem using STRIPS / goal-stack planning for Blocks World, logistics, or robot navigation.",
        "learning_outcomes": [
            "Model MOVE / PICK / DELIVER with STRIPS preconditions, add lists, and delete lists.",
            "Use goal-stack decomposition: Delivered(Package) -> Holding -> At(Package) -> paths -> return to base.",
            "Plan around user-defined obstacles on a warehouse grid (BFS paths + STRIPS operators).",
            "Visualize and execute the generated plan step-by-step in a web UI."
        ],
        "simple_explanation": "You place the robot, package, delivery point, and obstacles on a grid. The AI builds a goal stack (deliver package, then return to charging), expands missing preconditions into subgoals, generates MOVE/PICK/DELIVER actions, then animates the robot cell by cell.",
        "why_needed": "Warehouse robots cannot hard-code every path. They need planners that sequence physical operators while respecting obstacles and compound goals.",
        "real_life_example": "Robot starts at (1,1), picks a package at (2,5), delivers to (6,6), returns to base -- avoiding obstacles (2,2),(3,2),(4,2),(4,3). The UI shows the map, goal-stack trace, STRIPS schemas, and live execution.",
        "where_used": [
            "Automated Guided Vehicles (AGVs) in smart warehouses",
            "NASA rover activity planning",
            "Industrial pick-and-place robot sequencing",
            "Indoor delivery / logistics robots"
        ],
        "libraries": [
            {"name": "Standard Python", "type": "Built-in", "purpose": "STRIPS state sets, BFS pathfinding, goal-stack plan assembly."}
        ],
        "installation": "# Standard Python built-in, no external libraries required\npython --version",
        "algorithm_steps": [
            "1. Read user warehouse config: grid size, robot start, package, delivery, obstacles, goal.",
            "2. Push compound goal: Delivered(Package) ∧ At(Robot, Charging).",
            "3. Expand DELIVER -> need Holding(Package) and At(Robot, Delivery).",
            "4. Expand Holding -> PICK -> need At(Robot, Package); BFS path for MOVE steps.",
            "5. Generate carrying path Package -> Delivery; apply DELIVER STRIPS op.",
            "6. If return-to-base selected, BFS path Delivery -> Start with MOVE ops.",
            "7. Emit plan list + planning trace + animation frames.",
            "8. UI executes frames so the robot moves cell by cell."
        ],
        "non_ui_file": "practical_09_planning.py",
        "non_ui_path": "practicals/practical_09_planning/non_ui.py",
        "code_functions": [
            {"name": "plan_warehouse_grid(payload)", "purpose": "Goal-stack warehouse planner on a user grid with obstacles."},
            {"name": "bfs_path(start, goal, rows, cols, obstacles)", "purpose": "Shortest obstacle-avoiding path for MOVE sequences."},
            {"name": "StripsAction.apply(state)", "purpose": "Applies Add/Delete lists to the world state."},
            {"name": "run_planning_problem(...)", "purpose": "Dispatcher for grid warehouse, legacy warehouse, or Blocks World."}
        ],
        "advantages": [
            "Connects syllabus STRIPS theory to a visible robot map.",
            "User inputs change the plan (obstacles alter MOVE sequences).",
            "Goal-stack trace shows why PICK/DELIVER subgoals appear.",
            "Execute Plan animates operators for demos and viva."
        ],
        "limitations": [
            "Classical STRIPS assumes deterministic, fully observable worlds.",
            "Simple goal-stack does not fully solve interleaved Sussman-style conflicts.",
            "Grid moves are unit steps; continuous kinematics are not modelled."
        ],
        "comparison_title": "State-Space Planning vs STRIPS vs Goal-Stack Planning",
        "comparison_headers": ["Approach", "State Representation", "Search Direction", "Handling Goal Interactions"],
        "comparison_rows": [
            ["State-Space Search", "Explicit graph nodes", "Forward (Progression) or Backward (Regression)", "Explores all valid transitions systematically"],
            ["STRIPS Planning", "Predicates with Add/Delete lists", "Operator application under preconditions", "Causal links via preconditions"],
            ["Goal-Stack Planning", "LIFO stack of goals/subgoals", "Backward from compound goals", "Visible subgoal expansion (this practical)"]
        ],
        "report_summary": {
            "aim": "To develop an AI warehouse robot planner using STRIPS and goal-stack planning with a web-based UI.",
            "theory": "STRIPS actions (MOVE, PICK, DELIVER) change predicate sets. Goal-stack planning expands Delivered(Package) into Holding and location subgoals, then return-to-base.",
            "requirements": "Python 3.12+, Flask (UI).",
            "result": "For a 7x7 warehouse with four obstacles, the planner generated a complete MOVE->PICK->MOVE->DELIVER->return plan and the UI executed it cell-by-cell.",
            "conclusion": "Combining STRIPS schemas with goal-stack decomposition yields auditable warehouse robot plans suitable for educational demos."
        },
        "viva_questions": [
            {"q": "What does STRIPS stand for and what are its components?", "a": "Stanford Research Institute Problem Solver. An action has Name, Preconditions, Add Effects, and Delete Effects."},
            {"q": "How does goal-stack planning work in this warehouse demo?", "a": "The top-level goal Delivered(Package) requires DELIVER, which needs Holding and At(Delivery); Holding needs PICK and At(Package); paths become MOVE operators; then return-to-base is stacked."},
            {"q": "Why avoid obstacles during MOVE generation?", "a": "Because At(Robot, obstacle) is illegal; BFS finds a free 4-connected path before emitting MOVE actions."},
            {"q": "What is the Sussman Anomaly?", "a": "A Blocks World case where achieving one subgoal first undoes another -- showing naive non-interleaved goal stacks can fail."},
            {"q": "Difference between PICK and DELIVER delete lists?", "a": "PICK deletes At(Package, Loc) and Free(Robot); DELIVER deletes Holding(Robot, Package) and adds Delivered + Free."}
        ]
    },
    10: {
        "id": 10,
        "number_str": "Practical 10",
        "title": "Markov Decision Processes & Value Iteration",
        "category": "Decision Making",
        "short_description": "Implement Bellman Value Iteration for sequential decision-making in a Smart Irrigation System for Gujarat farmers across Cotton, Groundnut, and Wheat crops.",
        "syllabus_definition": "Implement value iteration or policy-based decision making in a grid-world or similar sequential decision-making environment.",
        "learning_outcomes": [
            "Model sequential agricultural decisions as a Markov Decision Process (S, A, P, R, gamma).",
            "Apply the Bellman Optimality Equation iteratively to compute state values V(s).",
            "Extract the optimal irrigation policy pi*(s) from converged utility values.",
            "Demonstrate how tomorrow's rain forecast and water scarcity shift the optimal policy."
        ],
        "simple_explanation": "Imagine a farmer in Gujarat growing cotton, groundnut, or wheat. Every day, they must decide: does the crop need water? Should the pump be turned ON or OFF? If soil moisture is dry (25%) but rain is expected tomorrow, a fixed rule might waste water and risk waterlogging. Value Iteration calculates the long-term expected returns of all actions, choosing the policy that maximizes crop yield while minimizing water and electricity costs.",
        "why_needed": "Conventional irrigation schedules blindly pump water on a timer, wasting groundwater and electricity. In dynamic farming with weather uncertainty and soil drying, MDPs determine policies that are robust to rainfall forecasts and water scarcity.",
        "real_life_example": "Smart Irrigation System in Gujarat: A farmer enters soil moisture (25%), temperature (35 deg C), rain forecast ('Rain expected'), water availability ('Medium'), and crop ('Cotton at Flowering'). The AI runs Value Iteration over a 10-state MDP (5 moisture levels x 2 rain forecasts), recommending Low Irrigation (10L) to preserve water and avoid waterlogging penalties when rain arrives.",
        "where_used": [
            "Precision Smart Farming & Automated Drip Irrigation",
            "Reservoir & Dam Water Release Scheduling",
            "HVAC Energy Optimization Policies in Large Facilities",
            "Autonomous Electric Vehicle Charging Strategies"
        ],
        "libraries": [
            {"name": "Standard Python", "type": "Built-in", "purpose": "State-value mapping, Bellman dynamic programming updates, and policy extraction."},
            {"name": "math / time", "type": "Built-in", "purpose": "Probabilistic transition normalization and convergence timing."}
        ],
        "installation": "# Uses standard Python built-ins\npython --version",
        "algorithm_steps": [
            "1. Define MDP States: 5 Soil Moisture levels (Very Dry, Dry, Optimal, Wet, Waterlogged) x 2 Rain Forecasts (No Rain, Rain Expected) = 10 states.",
            "2. Define Actions: No Irrigation (0L), Low (10L), Medium (20L), High Irrigation (30L).",
            "3. Formulate Reward Model R(s, a): Crop health suitability score minus water cost (adjusted by scarcity), electricity pumping cost, and drought/waterlogging penalties.",
            "4. Define Transition Model P(s' | s, a): Models temperature evapotranspiration drying rate and natural precipitation probabilities.",
            "5. Initialize State Values V_0(s) = 0 for all 10 states.",
            "6. For iteration k = 1, 2, ... compute Bellman updates: V_{k+1}(s) = max_a [ R(s, a) + gamma * sum_{s'} P(s'|s,a) V_k(s') ].",
            "7. Track maximum change delta = max_s |V_{k+1}(s) - V_k(s)| until delta < 0.0001 (convergence).",
            "8. Extract Optimal Policy: pi*(s) = argmax_a Q(s, a) and compute water/electricity savings."
        ],
        "non_ui_file": "practical_10_value_iteration.py",
        "non_ui_path": "practicals/practical_10_value_iteration/non_ui.py",
        "code_functions": [
            {"name": "run_smart_irrigation_value_iteration(...)", "purpose": "Executes Bellman Value Iteration for 10-state farming MDP and extracts policy."},
            {"name": "compute_reward(m, r, action)", "purpose": "Calculates immediate crop health benefit minus water and electricity pumping costs."},
            {"name": "transition_probabilities(m, r, action)", "purpose": "Stochastic transitions accounting for rain probability and temperature evapotranspiration."}
        ],
        "advantages": [
            "Guaranteed convergence to the unique optimal value function V*(s).",
            "Directly handles stochastic weather forecasts and uncertain future rain.",
            "Produces a complete policy for every possible field condition.",
            "Quantifies water and electricity savings against fixed schedules."
        ],
        "limitations": [
            "Requires modeling transition probabilities P(s'|s, a) and reward functions.",
            "Discretization of continuous soil moisture into discrete states.",
            "Computation scales with the number of states and actions."
        ],
        "comparison_title": "Fixed-Rule Irrigation vs Value Iteration MDP Policy",
        "comparison_headers": ["Feature", "Fixed Rule (If Moisture < 30%)", "Value Iteration MDP Policy"],
        "comparison_rows": [
            ["Decision Horizon", "Immediate condition only (myopic)", "Long-term cumulative expected returns (gamma = 0.90)"],
            ["Rain Forecast Response", "Blindly pumps water, risking waterlogging", "Anticipates rain tomorrow, delaying pumping to save water"],
            ["Water Scarcity Adaptation", "Fixed pump volume regardless of aquifer level", "Shifts policy to conservative watering when water is scarce"],
            ["Mathematical Basis", "Hardcoded threshold heuristic", "Bellman Optimality Dynamic Programming"],
            ["Resource Savings", "High water waste & excessive electricity", "Saves up to 66.7% water & electricity while preserving yield"]
        ],
        "report_summary": {
            "aim": "To implement Value Iteration on a sequential decision-making Smart Irrigation MDP for Gujarat crops.",
            "theory": "Markov Decision Processes model decision-making under uncertainty where soil moisture transitions depend on irrigation actions, temperature evapotranspiration, and probabilistic rainfall.",
            "requirements": "Python 3.12+, Flask (Web UI).",
            "result": "Value Iteration converged in 30 iterations. When rain is expected tomorrow, the policy smartly switches to No/Low Irrigation, saving 20L of water per square meter.",
            "conclusion": "Value Iteration provides an adaptive, water-saving decision-support policy for agricultural sustainability."
        },
        "viva_questions": [
            {"q": "What is the Bellman Optimality Equation used in Smart Irrigation?", "a": "V*(s) = max_a [ R(s, a) + gamma * sum_{s'} P(s'|s, a) V*(s') ], balancing immediate pumping cost with future soil moisture health."},
            {"q": "Why does rain expected tomorrow change the optimal action from High to Low Irrigation?", "a": "Because natural rain will transition the soil to optimal moisture with 85% probability, making heavy pumping redundant and avoiding waterlogging penalties."},
            {"q": "What is the role of the discount factor gamma in irrigation?", "a": "Gamma determines how heavily future soil states affect today's irrigation decision. High gamma (0.90) ensures the agent cares about tomorrow's weather."},
            {"q": "How does water scarcity affect the policy in Gujarat farming?", "a": "Under Low water availability, the water cost penalty increases, shifting the optimal policy toward water conservation."},
            {"q": "What is the difference between a state value V(s) and a Q-value Q(s, a)?", "a": "V(s) is the expected long-term return from state s under the optimal policy, while Q(s, a) is the expected return of taking action a from state s and following the optimal policy thereafter."}
        ]
    },
    11: {
        "id": 11,
        "number_str": "Practical 11",
        "title": "AI-Based Crop Disease Advisory & Farming Rule Reasoning System",
        "category": "Logic & Automated Reasoning",
        "short_description": "Represent agricultural pest and disease knowledge using Propositional and First-Order Logic; perform Forward Chaining via Modus Ponens and SymPy Resolution Refutation.",
        "syllabus_definition": "Represent a real-world problem using propositional logic or first-order logic and perform logical inference to derive conclusions using an AI reasoning approach.",
        "learning_outcomes": [
            "Represent crop pathology and agronomic symptoms as Propositional propositions and First-Order Logic predicates (e.g., LeafSpots(x), HighHumidity(x)).",
            "Implement Forward Chaining deduction with Modus Ponens to derive diagnosis and treatment advisories.",
            "Perform formal Resolution Refutation proofs in CNF using SymPy logic to mathematically verify query validity.",
            "Trace deduction step-by-step with rule activations, universal quantifier instantiation, and contradiction detection."
        ],
        "simple_explanation": "A farmer enters field observations (leaf spots, high humidity, insect pests, leaf curling, etc.). The AI reasoning engine applies agronomic IF-THEN rules using formal Modus Ponens deduction and First-Order Logic universal quantification to infer crop disease risks (fungal risk, blight alert, pesticide warning) and recommend precise actions.",
        "why_needed": "Unlike statistical or black-box ML models that can hallucinate, logical deduction provides guaranteed soundness: if the field observations and rules are sound, the inferred advisory is mathematically proven, fully explainable, and transparent for agricultural safety.",
        "real_life_example": "Smart Crop Disease Advisory in Cotton & Groundnut: A farmer in Gujarat notices leaf spots and high humidity. The AI engine applies Rule R2: (LeafSpots(x) AND HighHumidity(x)) -> FungalRisk(x), concluding Fungal Disease Risk. Applying R3 flags urgent expert inspection. Every conclusion is backed by an auditable Modus Ponens deduction chain and SymPy CNF refutation proof.",
        "where_used": [
            "Agricultural Decision Support Systems (Crop Protection Advisory)",
            "Plant Pathology Expert Systems & Diagnostic Engines",
            "Automated Farming Compliance & Chemical Application Verification",
            "Ontological Knowledge Graphs & Semantic Agro-Informatics"
        ],
        "libraries": [
            {"name": "sympy", "type": "External", "purpose": "Symbolic Boolean logic, CNF conversion, and resolution refutation theorem proving."},
            {"name": "Standard Python", "type": "Built-in", "purpose": "Forward chaining inference engine with Horn clause evaluation and first-order ground instantiation."}
        ],
        "installation": "pip install sympy",
        "algorithm_steps": [
            "1. Map farmer observations (spots, humidity, pests, curling, etc.) to atomic propositions P, H, Y, W, I, C, M.",
            "2. Define Knowledge Base Horn clauses: R1: P -> Inspect, R2: (P AND H) -> FungalRisk, R5: (I AND C) -> PesticideWarning, etc.",
            "3. Instantiate First-Order Logic formulas: replace universal variable x with concrete field identifier (e.g., FieldA).",
            "4. Forward Chaining: Match antecedents with asserted facts, fire triggered rules using Modus Ponens, and expand working memory until no new conclusions can be derived.",
            "5. Resolution Refutation: Assert (KB AND NOT(Query)), transform into Conjunctive Normal Form (CNF), and test satisfiability with SymPy.",
            "6. Contradiction Detection: If (KB AND NOT(Query)) simplifies to False (contradiction ⊥), the target query is mathematically proven.",
            "7. Synthesize risk assessment HUD, agronomic advisory report, and animated foliar symptom simulation."
        ],
        "non_ui_file": "practical_11_logic.py",
        "non_ui_path": "practicals/practical_11_logic/non_ui.py",
        "code_functions": [
            {"name": "forward_chaining_crop_advisory(facts, field_name, crop_type, target_query)", "purpose": "Applies Modus Ponens across agronomic Horn clauses with step trace and FOL ground instantiation."},
            {"name": "sympy_crop_resolution_proof(facts, target_query)", "purpose": "Converts crop KB and negated query to CNF and validates refutation contradiction."},
            {"name": "run_logic_reasoning(field_name, crop_type, facts, query)", "purpose": "Master reasoning dispatcher combining forward chaining, resolution proof, and risk classification."}
        ],
        "advantages": [
            "Mathematical soundness: Conclusions are provably correct given the agronomic premises.",
            "Zero black-box ambiguity: Every advice recommendation shows the exact triggering rule and fact chain.",
            "First-Order Logic allows generic rules (∀x) to instantiate across any specific farm field.",
            "Resolution Refutation provides formal automated theorem proving."
        ],
        "limitations": [
            "Binary logic assumes crisp True/False observations; borderline symptoms need fuzzy or probabilistic extensions.",
            "Knowledge base requires agronomic domain experts to handcraft and maintain rules.",
            "FOL with function symbols can be semi-decidable in worst-case unbounded domains."
        ],
        "comparison_title": "Propositional Logic vs First-Order Logic (FOL) in Crop Disease Reasoning",
        "comparison_headers": ["Feature", "Propositional Logic", "First-Order Logic (FOL)"],
        "comparison_rows": [
            ["Representation", "Atomic boolean variables (e.g. P = LeafSpots, H = Humidity)", "Predicates with objects (e.g. LeafSpots(FieldA), HighHumidity(FieldA))"],
            ["Generalization", "Must write duplicate rules for every individual field", "Single universal rule applies to any field: ∀x [(LeafSpots(x) ∧ HighHumidity(x)) → FungalRisk(x)]"],
            ["Expressive Power", "Simple propositional connectives (∧, ∨, ¬, →)", "Objects, properties, relations, and quantifiers (∀, ∃)"],
            ["Inference Method", "Truth tables, propositional resolution, propositional Horn chaining", "Unification, generalized Modus Ponens, first-order resolution"],
            ["Practical 11 Demo", "Evaluates P ∧ H → R and proves R via CNF refutation", "Instantiates ∀x with concrete farmer input 'FieldA' / 'Plot-1'"]
        ],
        "report_summary": {
            "aim": "To represent agricultural crop pathology knowledge using Propositional and First-Order Logic and perform automated logical inference using Forward Chaining and Resolution Refutation.",
            "theory": "Knowledge bases represent agronomic facts and IF-THEN rules as Horn clauses. Forward Chaining uses Modus Ponens iteratively to derive actionable conclusions. SymPy Resolution Refutation converts (KB ∧ ¬Query) into CNF to prove theorems via proof by contradiction.",
            "requirements": "Python 3.12+, Flask, SymPy.",
            "result": "For field observations (Leaf spots + High humidity), forward chaining fired rules R1, R2, R3, proving Fungal Disease Risk and recommending Urgent Expert Inspection. SymPy refutation produced a CNF contradiction (False), proving the conclusion with mathematical certainty.",
            "conclusion": "Automated logical reasoning provides transparent, explainable, and provably sound AI decision support for agricultural disease management."
        },
        "viva_questions": [
            {"q": "What is Modus Ponens and how is it used in crop disease diagnosis?", "a": "Modus Ponens is the inference rule: if premise P is True and implication P -> Q is True, then Q must be True. For example, if LeafSpots is True and LeafSpots -> InspectLeaves is in the KB, we deduce InspectLeaves is True."},
            {"q": "What is the difference between Propositional Logic and First-Order Logic in this practical?", "a": "Propositional logic uses isolated symbols like P and H without identifying objects. FOL uses predicates like LeafSpots(x) and quantifiers like ∀x, allowing one rule to apply to any field (e.g., field 'FieldA') via substitution {x/FieldA}."},
            {"q": "How does Resolution Refutation prove a disease risk query?", "a": "To prove query Q, we assert its negation ¬Q along with the Knowledge Base. We convert (KB ∧ ¬Q) to Conjunctive Normal Form (CNF). If this formula simplifies to False (contradiction ⊥), then Q must be True."},
            {"q": "What is a Horn Clause and why is it preferred for expert systems?", "a": "A Horn clause is a disjunction of literals with at most one positive literal (e.g. ¬A ∨ ¬B ∨ C, which is logically equivalent to A ∧ B -> C). Forward chaining on Horn clauses runs in linear time O(n), making it extremely fast."},
            {"q": "Why is logical reasoning chosen over Deep Learning for certain farming advisories?", "a": "Logical reasoning guarantees 100% explainability, auditability, and zero hallucination. In agricultural pesticide safety, farmers need to know exactly which rule triggered a toxic chemical warning."}
        ]
    },
    12: {
        "id": 12,
        "number_str": "Practical 12",
        "title": "AI Learning Model Comparison Using a Student Performance Dataset",
        "category": "Machine Learning",
        "short_description": "Train and benchmark k-NN, Decision Tree, Naive Bayes, and Perceptron on the UCI Student Performance dataset with early-warning pass/fail prediction, confusion matrices, and explainability.",
        "syllabus_definition": "Implement a simple AI learning model such as k-NN, decision tree, Naive Bayes, or perceptron and compare results on a toy dataset.",
        "learning_outcomes": [
            "Load, preprocess, and inspect real-world datasets (UCI Student Performance and UCI Iris).",
            "Implement and train 4 distinct supervised machine learning paradigms (k-NN, Decision Tree, Gaussian Naive Bayes, Perceptron).",
            "Perform fair multi-model benchmarking on identical train/test holdout splits.",
            "Evaluate models using Accuracy, Precision, Recall, F1-Score, Execution Latencies, and Confusion Matrices.",
            "Understand the impact of feature scaling (StandardScaler) on distance-based vs tree-based models.",
            "Interpret decision logic using exported Decision Tree rules and test real-time single student profiles."
        ],
        "simple_explanation": "A college wants to study whether study time, attendance, past failures, and parental education can help predict whether a student is likely to pass or fail before final exams. The application loads student records, trains four AI algorithms on identical train/test splits, compares their Accuracy, Precision, Recall, F1-scores, and confusion matrices, and allows testing interactive student profiles.",
        "why_needed": "Writing manual rules for complex student outcomes with dozens of factors is impossible. Supervised machine learning algorithms automatically learn decision patterns from historical labeled data to identify at-risk students proactively.",
        "real_life_example": "College Student Academic Early-Warning System: Academic advisors analyze early semester indicators (study time, failures, absences, parental education). AI models predict whether a student is on track to Pass (G3 >= 10) or Fail (G3 < 10) weeks before final examinations, enabling targeted mentoring.",
        "where_used": [
            "Academic Early Warning & Student Retention Systems",
            "Credit Risk Scoring & Loan Default Prediction",
            "Healthcare Patient Prognosis & Disease Stratification",
            "Customer Churn Prediction in Subscription Services"
        ],
        "libraries": [
            {"name": "scikit-learn", "type": "External", "purpose": "Model implementations (KNeighborsClassifier, DecisionTreeClassifier, GaussianNB, Perceptron), data splitting, and evaluation metrics."},
            {"name": "pandas", "type": "External", "purpose": "Tabular dataset loading, inspection, and column selection."},
            {"name": "numpy", "type": "External", "purpose": "Matrix operations, numerical array transformations, and feature scaling."}
        ],
        "installation": "pip install scikit-learn pandas numpy",
        "algorithm_steps": [
            "1. Load dataset from CSV (UCI Student Performance or UCI Iris) and display record counts and class balance.",
            "2. Prepare data: select input features (studytime, failures, absences, Medu, Fedu, etc.), encode categoricals, and scale features for distance/linear models.",
            "3. Split data into training and testing sets (e.g. 80% train, 20% test holdout) using a fixed random seed.",
            "4. Train k-NN (k=5), Decision Tree (max_depth=4), Gaussian Naive Bayes, and Perceptron on the same training split.",
            "5. Evaluate models on test holdout: compute Accuracy, Precision, Recall, F1-score, and Confusion Matrices.",
            "6. Generate interpretable Decision Tree rules for transparent explainability.",
            "7. Test interactive single student profiles to observe multi-model predictions and confidence scores.",
            "8. Export evaluation results and comparison metrics to a downloadable CSV report."
        ],
        "non_ui_file": "practical_12_learning.py",
        "non_ui_path": "practicals/practical_12_learning/non_ui.py",
        "code_functions": [
            {"name": "get_dataset_info(dataset_name)", "purpose": "Inspects records, columns, target distribution, and preview rows for Student Performance or Iris."},
            {"name": "train_and_compare_models(...)", "purpose": "Trains and benchmarks k-NN, Decision Tree, Naive Bayes, and Perceptron on identical stratified splits."},
            {"name": "predict_single_record(feature_values)", "purpose": "Generates real-time predictions across all 4 trained models for an interactive test profile."}
        ],
        "advantages": [
            "Fair comparative benchmark: Evaluates 4 foundational machine learning paradigms on identical data and splits.",
            "Decision Trees provide intuitive, human-readable rule branches without black-box opacity.",
            "Naive Bayes trains in milliseconds and performs reliably with probabilistic outputs.",
            "Interactive prediction allows students to test what-if scenarios on study time and absences."
        ],
        "limitations": [
            "k-NN is computationally expensive at inference time (lazy learner) and sensitive to irrelevant features.",
            "Perceptron can only separate linearly separable classes (fails on nonlinear XOR boundaries).",
            "Decision Trees are prone to overfitting without depth pruning or regularization.",
            "Student early warning models are educational demonstrations -- not automated grading or disciplinary tools."
        ],
        "comparison_title": "Supervised Learning Models Architecture Comparison",
        "comparison_headers": ["Algorithm", "Learning Paradigm", "Decision Boundary", "Training Speed", "Feature Scaling Needed"],
        "comparison_rows": [
            ["k-NN (k=5)", "Instance-Based (Lazy Learner)", "Nonlinear, local neighborhood Voronoi cells", "Instant O(1) (No training phase)", "Critical (Euclidean distance)"],
            ["Decision Tree", "Rule Induction (Eager Learner)", "Orthogonal axis-aligned hyperplanes", "Fast O(n * log n)", "Not Required (Invariant to scale)"],
            ["Gaussian Naive Bayes", "Probabilistic Generative", "Linear or Quadratic Bayesian boundary", "Very Fast O(n * d)", "Optional"],
            ["Perceptron", "Single-Layer Neural Unit", "Linear hyperplane", "Fast O(epochs * n * d)", "Recommended for gradient updates"]
        ],
        "report_summary": {
            "aim": "To implement, train, and compare k-NN, Decision Tree, Gaussian Naive Bayes, and Perceptron on the UCI Student Performance dataset for pass/fail prediction.",
            "theory": "Supervised learning algorithms learn predictive mapping functions from labeled training data. Different algorithms exhibit different inductive biases and decision boundaries.",
            "requirements": "Python 3.12+, Flask, scikit-learn, pandas, numpy.",
            "result": "On an 80/20 train/test holdout, models achieved between 74% and 79% test accuracy. Gaussian Naive Bayes and k-NN performed strongly, while the Decision Tree offered transparent decision rules.",
            "conclusion": "Model benchmarking reveals critical trade-offs between accuracy, interpretability, and latency. Explainability is essential for responsible educational AI applications."
        },
        "viva_questions": [
            {"q": "Why is the final grade G3 excluded from the input features in the Student Performance experiment?", "a": "Because G3 is the exact target being predicted (Pass: G3 >= 10, Fail: G3 < 10). Including G3 as an input would cause direct target leakage, giving the models 100% trivial accuracy without learning genuine predictive patterns."},
            {"q": "Why is feature scaling essential for k-NN and Perceptron but not for Decision Trees?", "a": "k-NN computes Euclidean distances and Perceptron updates weights via dot products, so features with larger ranges (e.g. absences: 0-75) would dwarf features with smaller ranges (e.g. failures: 0-3). Decision trees make independent single-feature threshold splits and are scale-invariant."},
            {"q": "What is the difference between Precision and Recall in student failure prediction?", "a": "Precision is: of all students predicted to fail, how many actually failed? Recall is: of all students who actually failed, how many did the AI successfully catch?"},
            {"q": "What is a Confusion Matrix and why is Accuracy alone insufficient?", "a": "A confusion matrix shows counts of True Positives, False Positives, True Negatives, and False Negatives. In imbalanced datasets (e.g. 70% pass, 30% fail), a naive model predicting 'Pass' for everyone would achieve 70% accuracy while failing to identify a single at-risk student."},
            {"q": "How does the conditional independence assumption in Naive Bayes affect its predictions?", "a": "It assumes each feature contributes independently to the probability of passing given the class, simplifying P(x|C) to the product of individual probabilities. While features like study time and past failures may correlate in reality, Naive Bayes often performs surprisingly well despite this assumption."}
        ]
    }
}
