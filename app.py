"""
AI Practical Laboratory - Main Flask Web Application
=====================================================
A unified educational platform containing all 12 Artificial Intelligence practicals
with both interactive UI demonstrations and standalone console Python scripts.
"""

import os
import sys
import subprocess
from flask import Flask, render_template, request, jsonify, send_file, send_from_directory, abort, Response

from practicals.metadata import PRACTICALS_METADATA

# Import algorithm logic modules
from practicals.practical_01_agent.logic import run_agent_simulation
from practicals.practical_02_search.logic import run_all_searches, run_single_search, depth_limited_search_water_tank
from practicals.practical_03_astar.logic import compare_heuristics, find_optimal_route
from practicals.practical_04_minimax.logic import get_ai_decision, arena_move, c4_empty_board
from practicals.practical_05_expert_system.logic import run_inference_engine, decision_arena
from practicals.practical_06_csp.logic import solve_map_coloring, solve_n_queens, generate_exam_timetable
from practicals.practical_07_bayesian.logic import infer_probabilities, bayesian_arena
from practicals.practical_08_mini_ai.logic import (
    classify_customer_ticket,
    submit_correction,
    get_helpdesk_history,
    ethics_report,
)
from practicals.practical_09_planning.logic import run_planning_problem
from practicals.practical_10_value_iteration.logic import run_value_iteration
from practicals.practical_11_logic.logic import run_logic_reasoning
from practicals.practical_12_learning.logic import (
    predict_sample,
    get_dataset_info,
    train_and_compare_models,
    predict_single_record
)

if getattr(sys, "frozen", False):
    BASE_DIR = sys._MEIPASS
    template_folder = os.path.join(BASE_DIR, "templates")
    static_folder = os.path.join(BASE_DIR, "static")
    app = Flask(__name__, template_folder=template_folder, static_folder=static_folder)
else:
    BASE_DIR = os.path.dirname(os.path.abspath(__file__))
    app = Flask(__name__)

SCREENSHOTS_DIR = os.path.join(BASE_DIR, "output_screenshots")


# ==============================================================================
# Page Routes
# ==============================================================================

@app.route("/")
def index():
    """Main dashboard displaying curriculum overview and all 12 practical cards."""
    return render_template("index.html", practicals=PRACTICALS_METADATA)


@app.route("/libraries")
def libraries():
    """Curriculum Python libraries and environment installation specification."""
    return render_template("libraries.html", practicals=PRACTICALS_METADATA)


@app.route("/practical/<int:practical_id>")
def practical_page(practical_id):
    """Unified practical page rendering educational sections and interactive UI."""
    if practical_id not in PRACTICALS_METADATA:
        abort(404)

    p_data = PRACTICALS_METADATA[practical_id]
    
    # Read the standalone non-UI code file for syntax display
    code_path = os.path.join(BASE_DIR, p_data["non_ui_path"].replace("/", os.sep))
    non_ui_code = "# Code file not found"
    if os.path.exists(code_path):
        with open(code_path, "r", encoding="utf-8") as f:
            non_ui_code = f.read()

    return render_template("practical.html", p=p_data, non_ui_code=non_ui_code)


@app.route("/download/<int:practical_id>/non_ui")
def download_non_ui(practical_id):
    """Allows college students to download the standalone runnable Python script."""
    if practical_id not in PRACTICALS_METADATA:
        abort(404)

    p_data = PRACTICALS_METADATA[practical_id]
    code_path = os.path.join(BASE_DIR, p_data["non_ui_path"].replace("/", os.sep))
    if not os.path.exists(code_path):
        abort(404)

    download_name = f"practical_{practical_id:02d}_{p_data['category'].lower().replace(' ', '_')}.py"
    return send_file(code_path, as_attachment=True, download_name=download_name)


@app.route("/download/<int:practical_id>/ui")
def download_ui_program(practical_id):
    """Download the complete standalone UI program for one practical (1–12)."""
    if practical_id not in PRACTICALS_METADATA:
        abort(404)

    ui_rel = f"ui_programs/practical_{practical_id:02d}_ui.py"
    code_path = os.path.join(BASE_DIR, ui_rel.replace("/", os.sep))
    if not os.path.exists(code_path):
        abort(404)

    download_name = f"Download_Practical_{practical_id:02d}_UI_Program.py"
    return send_file(code_path, as_attachment=True, download_name=download_name)


@app.route("/output_screenshots/<filename>")
def serve_screenshot(filename):
    """Serves generated output screenshots."""
    return send_from_directory(SCREENSHOTS_DIR, filename)


# ==============================================================================
# REST API Endpoints for Interactive UI
# ==============================================================================

@app.route("/api/practical/1/run", methods=["POST"])
def api_practical_1():
    try:
        data = request.get_json() or {}
        agent_type = data.get("agent_type", "reflex")
        temp = float(data.get("temperature", 29.0))
        target = float(data.get("target_temp", 22.0))
        is_dirty = bool(data.get("is_dirty", True))
        result = run_agent_simulation(agent_type, temp, is_dirty, target)
        return jsonify(result)
    except Exception as e:
        return jsonify({"error": str(e)}), 400


@app.route("/api/practical/2/run", methods=["POST"])
def api_practical_2():
    try:
        data = request.get_json() or {}
        start = (data.get("start") or "Warehouse").strip()
        goal = (data.get("goal") or "Market").strip()
        mode = (data.get("mode") or "compare").strip().lower()
        algorithm = (data.get("algorithm") or "ucs").strip().lower()

        # Legacy letter nodes for older clients / tests
        if len(start) == 1 and start.isalpha():
            start = start.upper()
        if len(goal) == 1 and goal.isalpha():
            goal = goal.upper()

        if mode == "single":
            result = run_single_search(algorithm=algorithm, start=start, goal=goal)
        else:
            result = run_all_searches(start=start, goal=goal)
        return jsonify(result)
    except Exception as e:
        return jsonify({"error": str(e)}), 400


@app.route("/api/practical/2/dls-water-tank", methods=["POST"])
def api_practical_2_dls():
    """Interactive DLS Water Tank simulation & solver."""
    try:
        data = request.get_json() or {}
        limit = int(data.get("limit", 6))
        goal = int(data.get("goal", 4))
        cap_a = int(data.get("capacity_a", 5))
        cap_b = int(data.get("capacity_b", 3))
        start_a = int(data.get("start_a", 0))
        start_b = int(data.get("start_b", 0))
        result = depth_limited_search_water_tank(
            limit=limit,
            goal=goal,
            capacity_a=cap_a,
            capacity_b=cap_b,
            start_a=start_a,
            start_b=start_b,
        )
        return jsonify(result)
    except Exception as e:
        return jsonify({"error": str(e)}), 400


@app.route("/api/practical/3/run", methods=["POST"])
def api_practical_3():
    try:
        data = request.get_json() or {}
        start = (data.get("start") or "Pharmacy").strip()
        goal = (data.get("goal") or "Emergency").strip()
        mode = (data.get("mode") or "compare").strip().lower()
        heuristic = (data.get("heuristic") or "manhattan").strip().lower()

        if mode == "single":
            result = find_optimal_route(start=start, goal=goal, heuristic=heuristic)
        else:
            result = compare_heuristics(start=start, goal=goal)
        return jsonify(result)
    except Exception as e:
        return jsonify({"error": str(e)}), 400


@app.route("/api/practical/4/run", methods=["POST"])
def api_practical_4():
    try:
        data = request.get_json() or {}
        # New AI Game Arena payload
        if data.get("game"):
            result = arena_move(data)
            return jsonify(result)
        # Legacy Tic-Tac-Toe: board only (Human X, AI O)
        board = data.get("board", [""] * 9)
        algorithm = data.get("algorithm", "alphabeta")
        difficulty = data.get("difficulty", "hard")
        result = get_ai_decision(board, algorithm=algorithm, difficulty=difficulty)
        return jsonify(result)
    except Exception as e:
        return jsonify({"error": str(e)}), 400


@app.route("/api/practical/4/new", methods=["POST"])
def api_practical_4_new():
    """Reset / create a fresh game state for the arena."""
    try:
        data = request.get_json() or {}
        game = (data.get("game") or "ttt").lower()
        if game in ("connect4", "connect_four", "c4"):
            return jsonify({"game": "connect4", "board": c4_empty_board(), "winner": None})
        if game == "nim":
            stones = int(data.get("stones", 7))
            return jsonify({"game": "nim", "stones": stones, "winner": None})
        return jsonify({"game": "ttt", "board": [""] * 9, "winner": None})
    except Exception as e:
        return jsonify({"error": str(e)}), 400


@app.route("/api/practical/5/run", methods=["POST"])
def api_practical_5():
    try:
        data = request.get_json() or {}
        # New Decision Arena: loan / traffic / maintenance
        if data.get("app") or data.get("mode"):
            result = decision_arena(data)
            return jsonify(result)
        # Legacy IT help-desk expert system
        symptoms = data.get("symptoms", [])
        result = run_inference_engine(symptoms)
        return jsonify(result)
    except Exception as e:
        return jsonify({"error": str(e)}), 400


@app.route("/api/practical/6/run", methods=["POST"])
def api_practical_6():
    try:
        data = request.get_json() or {}
        problem = (data.get("problem") or "exam_timetable").strip().lower()
        if problem in ("exam_timetable", "timetable", "exam"):
            result = generate_exam_timetable(data)
        elif problem == "n_queens":
            result = solve_n_queens(4)
        else:
            num_colors = int(data.get("num_colors", 3))
            result = solve_map_coloring(num_colors=num_colors)
        return jsonify(result)
    except Exception as e:
        return jsonify({"error": str(e)}), 400


@app.route("/api/practical/7/run", methods=["POST"])
def api_practical_7():
    try:
        data = request.get_json() or {}
        # New health / machine Bayesian arena
        if data.get("app") or any(k in data for k in ("smoking", "age_group", "temperature", "vibration")):
            result = bayesian_arena(data)
            return jsonify(result)
        # Legacy weather evidence API
        evidence = data.get("evidence", {})
        result = infer_probabilities(evidence)
        return jsonify(result)
    except Exception as e:
        return jsonify({"error": str(e)}), 400


@app.route("/api/practical/8/run", methods=["POST"])
def api_practical_8():
    try:
        data = request.get_json() or {}
        action = (data.get("action") or "classify").lower()
        if action in ("correct", "feedback"):
            result = submit_correction(
                data.get("ticket", ""),
                data.get("predicted_category", ""),
                data.get("actual_category", ""),
                data.get("notes", ""),
            )
            return jsonify(result)
        if action in ("history",):
            return jsonify(get_helpdesk_history())
        if action in ("ethics", "ethics_report"):
            return jsonify(ethics_report())
        ticket_text = data.get("ticket", "") or data.get("ticket_text", "")
        result = classify_customer_ticket(ticket_text)
        return jsonify(result)
    except Exception as e:
        return jsonify({"error": str(e)}), 400


@app.route("/api/practical/9/run", methods=["POST"])
def api_practical_9():
    try:
        data = request.get_json() or {}
        problem = data.get("problem") or data.get("app") or "warehouse_grid"
        # Pass full payload so grid planner receives rows/robot/package/obstacles
        result = run_planning_problem(
            problem,
            item=data.get("item"),
            start=data.get("start") or data.get("robot_start"),
            **{k: v for k, v in data.items() if k not in ("problem", "app", "item", "start")},
        )
        return jsonify(result)
    except Exception as e:
        return jsonify({"error": str(e)}), 400


@app.route("/api/practical/10/run", methods=["POST"])
def api_practical_10():
    try:
        data = request.get_json() or {}
        gamma = float(data.get("gamma", 0.9))
        living = float(data.get("living_reward", -0.04))
        crop_type = data.get("crop_type", "Cotton")
        soil_moisture = float(data.get("soil_moisture", 25.0))
        temperature = float(data.get("temperature", 35.0))
        rain_forecast = data.get("rain_forecast", "No rain expected")
        water_availability = data.get("water_availability", "Medium")
        crop_stage = data.get("crop_stage", "Flowering")
        mode = data.get("mode", "smart_irrigation")
        result = run_value_iteration(
            gamma=gamma,
            living_reward=living,
            crop_type=crop_type,
            soil_moisture=soil_moisture,
            temperature=temperature,
            rain_forecast=rain_forecast,
            water_availability=water_availability,
            crop_stage=crop_stage,
            mode=mode,
        )
        return jsonify(result)
    except Exception as e:
        return jsonify({"error": str(e)}), 400


@app.route("/api/practical/11/run", methods=["POST"])
def api_practical_11():
    try:
        data = request.get_json() or {}
        facts = data.get("facts", ["LEAF_SPOTS", "HIGH_HUMIDITY"])
        query = data.get("query", "FUNGAL_RISK")
        field_name = data.get("field_name", "Field_A")
        crop_type = data.get("crop_type", "Cotton")
        result = run_logic_reasoning(
            selected_facts=facts,
            query=query,
            field_name=field_name,
            crop_type=crop_type
        )
        return jsonify(result)
    except Exception as e:
        return jsonify({"error": str(e)}), 400


@app.route("/api/practical/12/dataset-info", methods=["GET"])
def api_practical_12_dataset_info():
    try:
        ds_name = request.args.get("dataset", "student")
        info = get_dataset_info(ds_name)
        return jsonify(info)
    except Exception as e:
        return jsonify({"error": str(e)}), 400


@app.route("/api/practical/12/train", methods=["POST"])
def api_practical_12_train():
    try:
        data = request.get_json() or {}
        res = train_and_compare_models(
            dataset_name=data.get("dataset_name", "student"),
            custom_csv_text=data.get("custom_csv_text"),
            selected_features=data.get("selected_features"),
            target_col=data.get("target_col"),
            test_size=float(data.get("test_size", 0.20)),
            random_state=int(data.get("random_state", 42)),
            algorithms=data.get("algorithms"),
            knn_k=int(data.get("knn_k", 5)),
            tree_depth=int(data.get("tree_depth", 4)) if data.get("tree_depth") else None,
            perceptron_iter=int(data.get("perceptron_iter", 1000))
        )
        return jsonify(res)
    except Exception as e:
        return jsonify({"error": str(e)}), 400


@app.route("/api/practical/12/predict", methods=["POST"])
def api_practical_12_predict():
    try:
        data = request.get_json() or {}
        features = data.get("features", {})
        res = predict_single_record(features)
        return jsonify(res)
    except Exception as e:
        return jsonify({"error": str(e)}), 400


@app.route("/api/practical/12/upload", methods=["POST"])
def api_practical_12_upload():
    try:
        if "file" not in request.files:
            return jsonify({"error": "No file uploaded"}), 400
        file = request.files["file"]
        if file.filename == "":
            return jsonify({"error": "Empty filename"}), 400
        text = file.read().decode("utf-8", errors="replace")
        info = get_dataset_info(custom_csv_text=text)
        info["custom_csv_text"] = text
        return jsonify(info)
    except Exception as e:
        return jsonify({"error": str(e)}), 400


@app.route("/api/practical/12/export-csv", methods=["GET"])
def api_practical_12_export():
    try:
        from practicals.practical_12_learning.logic import TRAINED_SESSION
        rows = [
            ["Model Name", "Parameters", "Accuracy (%)", "Precision (%)", "Recall (%)", "F1-Score (%)", "Train Time (ms)", "Prediction Time (ms)"]
        ]
        for m in TRAINED_SESSION.get("benchmarks", []):
            rows.append([
                m["model_name"], m["parameters"], str(m["accuracy"]), str(m["precision"]),
                str(m["recall"]), str(m["f1_score"]), str(m["train_time_ms"]), str(m["pred_time_ms"])
            ])
        csv_lines = [",".join([f'"{cell}"' for cell in r]) for r in rows]
        csv_text = "\n".join(csv_lines)
        return Response(
            csv_text,
            mimetype="text/csv",
            headers={"Content-Disposition": "attachment; filename=ml_model_comparison_report.csv"}
        )
    except Exception as e:
        return jsonify({"error": str(e)}), 400


@app.route("/api/practical/12/run", methods=["POST"])
def api_practical_12():
    try:
        data = request.get_json() or {}
        # If calling training via /run
        if data.get("action") == "train" or "dataset_name" in data or "algorithms" in data:
            res = train_and_compare_models(
                dataset_name=data.get("dataset_name", "student"),
                custom_csv_text=data.get("custom_csv_text"),
                selected_features=data.get("selected_features"),
                target_col=data.get("target_col"),
                test_size=float(data.get("test_size", 0.20)),
                random_state=int(data.get("random_state", 42)),
                algorithms=data.get("algorithms"),
                knn_k=int(data.get("knn_k", 5)),
                tree_depth=int(data.get("tree_depth", 4)) if data.get("tree_depth") else None,
                perceptron_iter=int(data.get("perceptron_iter", 1000))
            )
            return jsonify(res)
        # If calling single prediction via /run
        elif data.get("action") == "predict":
            features = data.get("features", {})
            res = predict_single_record(features)
            return jsonify(res)
        # Default legacy signature for backward compatibility with test_app.py
        hours = float(data.get("study_hours", 22.0))
        att = float(data.get("attendance", 88.0))
        assign = float(data.get("assignments", 85.0))
        score = float(data.get("prev_score", 78.0))
        result = predict_sample(hours, att, assign, score)
        return jsonify(result)
    except Exception as e:
        return jsonify({"error": str(e)}), 400


@app.route("/api/practical/<int:practical_id>/console", methods=["POST"])
def api_practical_console(practical_id):
    """Run the standalone non-UI Python script and return console output."""
    if practical_id not in PRACTICALS_METADATA:
        abort(404)

    p_data = PRACTICALS_METADATA[practical_id]
    script_path = os.path.join(BASE_DIR, p_data["non_ui_path"].replace("/", os.sep))
    if not os.path.exists(script_path):
        return jsonify({"error": "Non-UI script not found", "stdout": "", "stderr": ""}), 404

    try:
        if getattr(sys, "frozen", False):
            import runpy
            import io
            import contextlib
            out_buf = io.StringIO()
            err_buf = io.StringIO()
            returncode = 0
            try:
                with contextlib.redirect_stdout(out_buf), contextlib.redirect_stderr(err_buf):
                    runpy.run_path(script_path, run_name="__main__")
            except SystemExit as se:
                returncode = se.code if isinstance(se.code, int) else 0
            except Exception as e:
                returncode = 1
                err_buf.write(str(e))

            return jsonify({
                "stdout": out_buf.getvalue(),
                "stderr": err_buf.getvalue(),
                "returncode": returncode,
                "script": p_data["non_ui_path"],
            })
        else:
            completed = subprocess.run(
                [sys.executable, script_path],
                capture_output=True,
                text=True,
                timeout=90,
                cwd=BASE_DIR,
            )
            return jsonify({
                "stdout": completed.stdout or "",
                "stderr": completed.stderr or "",
                "returncode": completed.returncode,
                "script": p_data["non_ui_path"],
            })
    except subprocess.TimeoutExpired:
        return jsonify({
            "error": "Script timed out after 90 seconds",
            "stdout": "",
            "stderr": "TimeoutExpired",
            "returncode": -1,
        }), 408
    except Exception as e:
        return jsonify({"error": str(e), "stdout": "", "stderr": str(e), "returncode": -1}), 400


# ==============================================================================
# Application Startup
# ==============================================================================

def auto_open_browser():
    """Wait for server startup and open default browser automatically."""
    import time
    import webbrowser
    time.sleep(1.2)
    try:
        webbrowser.open("http://127.0.0.1:5000")
    except Exception:
        pass


if __name__ == "__main__":
    import threading
    is_frozen = getattr(sys, "frozen", False)
    print("=" * 68)
    print("  AI PRACTICAL LABORATORY - 12 PRACTICAL PROGRAMS")
    print("  Interactive Artificial Intelligence Educational Platform")
    print("=" * 68)
    print("  [>] Serving Web Application on: http://127.0.0.1:5000")
    print("  [>] Opening web browser automatically...")
    print("  [i] Keep this window open while using the laboratory.")
    print("  [x] Press Ctrl+C or close this window to exit.")
    print("=" * 68)

    # Automatically launch browser in background
    threading.Thread(target=auto_open_browser, daemon=True).start()

    # In frozen mode, disable debug reloader to prevent duplicate processes
    app.run(host="127.0.0.1", port=5000, debug=not is_frozen)
