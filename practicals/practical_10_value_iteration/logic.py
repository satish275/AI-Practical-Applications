"""
Practical 10: Value Iteration & Markov Decision Processes (MDP)
==============================================================
Real-life Application: Smart Irrigation System for Gujarat Farmers
Crop options: Cotton, Groundnut, Wheat
Sequential decision-making under uncertainty (soil moisture, temperature, rain forecast, water availability).
Also maintains backward-compatible Grid-World MDP solver.
"""

import time
import math

# ---------------------------------------------------------------------------
# Smart Irrigation MDP Configuration & Constants
# ---------------------------------------------------------------------------

CROPS = ["Cotton", "Groundnut", "Wheat"]
STAGES = ["Seedling", "Vegetative", "Flowering", "Maturity"]

MOISTURE_LEVELS = [
    {"id": 0, "name": "Very Dry", "range": "0-20%", "min": 0, "max": 20},
    {"id": 1, "name": "Dry", "range": "21-40%", "min": 21, "max": 40},
    {"id": 2, "name": "Optimal", "range": "41-65%", "min": 41, "max": 65},
    {"id": 3, "name": "Wet", "range": "66-85%", "min": 66, "max": 85},
    {"id": 4, "name": "Waterlogged", "range": "86-100%", "min": 86, "max": 100},
]

RAIN_CONDITIONS = [
    {"id": 0, "name": "No Rain", "label": "No Rain Expected", "prob_rain": 0.05},
    {"id": 1, "name": "Rain Expected", "label": "Rain Expected Tomorrow", "prob_rain": 0.85},
]

IRRIGATION_ACTIONS = [
    {"id": "NO_WATER", "name": "No Irrigation", "short": "None", "water_l": 0, "pump": "OFF", "elec_kwh": 0.0, "icon": "fa-ban", "boost": 0},
    {"id": "LOW_WATER", "name": "Low Irrigation", "short": "Low (10L)", "water_l": 10, "pump": "ON (15 min)", "elec_kwh": 0.4, "icon": "fa-tint", "boost": 1},
    {"id": "MED_WATER", "name": "Medium Irrigation", "short": "Med (20L)", "water_l": 20, "pump": "ON (30 min)", "elec_kwh": 0.8, "icon": "fa-water", "boost": 2},
    {"id": "HIGH_WATER", "name": "High Irrigation", "short": "High (30L)", "water_l": 30, "pump": "ON (45 min)", "elec_kwh": 1.2, "icon": "fa-fill-drip", "boost": 3},
]


def discretize_moisture(pct):
    """Maps continuous soil moisture percentage to discrete level index (0-4)."""
    p = float(pct)
    if p < 25.0:
        return 0  # Very Dry
    elif p < 45.0:
        return 1  # Dry
    elif p < 68.0:
        return 2  # Optimal
    elif p < 85.0:
        return 3  # Wet
    else:
        return 4  # Waterlogged


def run_smart_irrigation_value_iteration(
    crop_type="Cotton",
    soil_moisture=25.0,
    temperature=35.0,
    rain_forecast="No rain expected",
    water_availability="Medium",
    crop_stage="Flowering",
    gamma=0.90,
    max_iterations=30,
    living_reward=-0.04
):
    """
    Executes Bellman Value Iteration for the Smart Irrigation MDP:
    V(s) = max_a [ R(s,a) + gamma * sum_{s'} P(s'|s,a) V(s') ]
    """
    start_time = time.perf_counter()
    crop_type = (crop_type or "Cotton").strip().capitalize()
    crop_stage = (crop_stage or "Flowering").strip().capitalize()
    rain_str = str(rain_forecast).strip().lower()
    rain_is_expected = ("rain expected" in rain_str and "no rain" not in rain_str) or (rain_str in ["rain", "yes", "true"])
    temp_val = float(temperature)
    moist_val = float(soil_moisture)

    # 1. State Space: 5 moisture levels x 2 rain conditions = 10 states
    # State key: (m_idx, r_idx) where m in [0..4], r in [0..1]
    num_moisture = len(MOISTURE_LEVELS)
    num_rain = len(RAIN_CONDITIONS)
    all_states = [(m, r) for m in range(num_moisture) for r in range(num_rain)]

    # 2. Environmental Factors
    # Evapotranspiration drying rate based on temperature (hot weather dries soil faster)
    if temp_val >= 40.0:
        evap_rate = 0.85
    elif temp_val >= 32.0:
        evap_rate = 0.65
    elif temp_val >= 22.0:
        evap_rate = 0.40
    else:
        evap_rate = 0.20

    # Water Cost Multiplier based on regional water availability in Gujarat
    water_cost_per_liter = {
        "Low": 0.22,      # High scarcity -> water is precious
        "Medium": 0.10,   # Normal borewell / canal supply
        "High": 0.04      # Abundant reservoir access
    }.get(water_availability, 0.10)

    # Crop Drought / Waterlogging Sensitivity Multiplier
    # Cotton at Flowering stage is heavily penalized for drought
    # Groundnut at Maturity is vulnerable to waterlogging (pod rotting)
    crop_multipliers = {
        "Cotton": {"drought": 1.4 if crop_stage == "Flowering" else 1.1, "waterlog": 1.0},
        "Groundnut": {"drought": 1.1, "waterlog": 1.5 if crop_stage == "Maturity" else 1.0},
        "Wheat": {"drought": 1.0, "waterlog": 1.2 if crop_stage == "Seedling" else 0.9},
    }.get(crop_type, {"drought": 1.1, "waterlog": 1.0})

    # 3. Reward Function R(s, a)
    # Evaluates crop health benefit, water cost, pumping electricity, and penalties
    def compute_reward(m_idx, r_idx, action):
        # Resulting base moisture after action boost
        new_m = min(4, m_idx + action["boost"])
        # If rain forecast is active, natural rain may add moisture
        if r_idx == 1:
            rain_bonus = 1.0  # Free natural watering
        else:
            rain_bonus = 0.0

        # Moisture suitability score
        if new_m == 2:  # Optimal
            crop_score = +12.0
        elif new_m == 3:  # Wet
            crop_score = +6.0
        elif new_m == 1:  # Dry
            crop_score = +1.0 - (4.0 * crop_multipliers["drought"])
        elif new_m == 0:  # Very Dry (Drought Stress)
            crop_score = -10.0 * crop_multipliers["drought"]
        else:  # Waterlogged (Root rot)
            crop_score = -12.0 * crop_multipliers["waterlog"]

        # Resource expenditure
        water_cost = action["water_l"] * water_cost_per_liter
        elec_cost = action["elec_kwh"] * 1.5

        # Rain wasted penalty: applying high water when rain is coming
        waste_penalty = 0.0
        if r_idx == 1 and action["boost"] >= 2:
            waste_penalty = 3.5  # Heavy penalty for redundant pumping before rain

        total_reward = crop_score - water_cost - elec_cost - waste_penalty + rain_bonus
        return round(total_reward, 3)

    # 4. Transition Probability Model P(s' | s, a)
    def transition_probabilities(m_idx, r_idx, action):
        transitions = []
        # Action moves moisture up by boost
        moist_after_action = min(4, m_idx + action["boost"])

        # Determine rain outcome
        p_rain = RAIN_CONDITIONS[r_idx]["prob_rain"]

        # Weather transition: probability rain condition tomorrow
        p_rain_tomorrow = 0.25 if r_idx == 0 else 0.35

        for rain_happens in [True, False]:
            p_rain_event = p_rain if rain_happens else (1.0 - p_rain)
            if p_rain_event <= 0.0:
                continue

            # Moisture shift with rain and evapotranspiration
            effective_m = moist_after_action
            if rain_happens:
                effective_m = min(4, effective_m + 2)  # Rain adds 2 moisture levels

            # Evapotranspiration drying branch
            for dries in [True, False]:
                p_dry_event = evap_rate if dries else (1.0 - evap_rate)
                final_m = max(0, effective_m - 1) if dries else effective_m

                # Tomorrow's rain forecast condition
                for next_r_idx in [0, 1]:
                    p_next_rain_forecast = p_rain_tomorrow if next_r_idx == 1 else (1.0 - p_rain_tomorrow)
                    prob = p_rain_event * p_dry_event * p_next_rain_forecast
                    if prob > 1e-4:
                        transitions.append(((final_m, next_r_idx), prob))

        # Normalize probabilities to ensure sum = 1.0
        total_p = sum(p for _, p in transitions)
        if total_p > 0:
            transitions = [(s_prime, p / total_p) for s_prime, p in transitions]
        return transitions

    # 5. Initialize Value Function V_0(s) = 0
    V = {s: 0.0 for s in all_states}
    history = []
    converged_iter = max_iterations

    # Value Iteration Loop
    for it in range(1, max_iterations + 1):
        V_new = dict(V)
        delta = 0.0

        for s in all_states:
            m_idx, r_idx = s
            q_values = []

            for act in IRRIGATION_ACTIONS:
                r_immediate = compute_reward(m_idx, r_idx, act)
                expected_future = 0.0
                for s_prime, prob in transition_probabilities(m_idx, r_idx, act):
                    expected_future += prob * V[s_prime]
                q_sa = r_immediate + gamma * expected_future
                q_values.append(q_sa)

            best_val = max(q_values)
            delta = max(delta, abs(best_val - V[s]))
            V_new[s] = best_val

        V = V_new

        # Track 2D values and policies at each iteration for convergence animation
        iter_values = [[round(V[(m, r)], 2) for r in range(num_rain)] for m in range(num_moisture)]
        iter_policy = []
        for m in range(num_moisture):
            row_p = []
            for r in range(num_rain):
                best_act_short = "None"
                best_q_val = -float('inf')
                for act in IRRIGATION_ACTIONS:
                    r_imm = compute_reward(m, r, act)
                    exp_fut = sum(p * V[s_prime] for s_prime, p in transition_probabilities(m, r, act))
                    q_val = r_imm + gamma * exp_fut
                    if q_val > best_q_val:
                        best_q_val = q_val
                        best_act_short = act["short"]
                row_p.append(best_act_short)
            iter_policy.append(row_p)

        history.append({
            "iteration": it,
            "delta": round(delta, 5),
            "max_value": round(max(V.values()), 3),
            "min_value": round(min(V.values()), 3),
            "values": iter_values,
            "policy": iter_policy,
        })

        if delta < 1e-4:
            converged_iter = it
            break

    # 6. Policy Extraction pi*(s) and Q-Values for all states
    policy_matrix = []
    values_matrix = []
    q_table = {}

    for m in range(num_moisture):
        row_policy = []
        row_values = []
        for r in range(num_rain):
            s = (m, r)
            best_act = None
            best_q = -float('inf')
            action_qs = []

            for act in IRRIGATION_ACTIONS:
                r_imm = compute_reward(m, r, act)
                exp_fut = sum(p * V[s_prime] for s_prime, p in transition_probabilities(m, r, act))
                q_val = round(r_imm + gamma * exp_fut, 3)
                action_qs.append({"action": act["name"], "short": act["short"], "q_val": q_val, "reward": r_imm})
                if q_val > best_q:
                    best_q = q_val
                    best_act = act

            row_policy.append(best_act["short"])
            row_values.append(round(V[s], 3))
            q_table[f"{m}_{r}"] = {
                "state": f"{MOISTURE_LEVELS[m]['name']} | {RAIN_CONDITIONS[r]['name']}",
                "best_action": best_act,
                "best_q": best_q,
                "all_actions": action_qs
            }
        policy_matrix.append(row_policy)
        values_matrix.append(row_values)

    # 7. Identify Farmer's Current State
    current_m_idx = discretize_moisture(moist_val)
    current_r_idx = 1 if rain_is_expected else 0
    curr_state_key = f"{current_m_idx}_{current_r_idx}"
    current_recommendation = q_table[curr_state_key]["best_action"]
    current_q_list = q_table[curr_state_key]["all_actions"]
    current_state_val = round(V[(current_m_idx, current_r_idx)], 3)

    # 8. Water & Electricity Savings vs Naive Fixed Timer Schedule (Blindly High 30L)
    naive_water_l = 30
    naive_elec_kwh = 1.2
    recommended_water_l = current_recommendation["water_l"]
    recommended_elec_kwh = current_recommendation["elec_kwh"]

    water_saved_l = max(0, naive_water_l - recommended_water_l)
    water_saved_pct = round((water_saved_l / naive_water_l) * 100, 1)
    elec_saved_kwh = round(max(0.0, naive_elec_kwh - recommended_elec_kwh), 2)

    # 9. Natural Language AI Explanation of Decision
    explanation_points = []
    if rain_is_expected:
        if current_recommendation["id"] in ["NO_WATER", "LOW_WATER"]:
            explanation_points.append(
                f"Rain is forecast tomorrow (85% probability). Value Iteration determined that natural precipitation "
                f"will restore soil moisture to {crop_type}'s optimal zone without expending ground water or electricity."
            )
            explanation_points.append(
                f"Skipping heavy pumping avoids a waterlogging penalty (-12.0) and saves {water_saved_l}L of water."
            )
        else:
            explanation_points.append(
                f"Soil moisture is critically low ({moist_val}%). Even with rain forecast, a light dose is advised to prevent wilting."
            )
    else:
        if current_m_idx in [0, 1]:
            explanation_points.append(
                f"Under dry sunny skies ({temp_val} deg C, Evapotranspiration={round(evap_rate*100)}%), "
                f"{current_recommendation['name']} is optimal to elevate moisture into the peak photosynthetic zone (+12.0 reward)."
            )
        else:
            explanation_points.append(
                f"Current soil moisture ({moist_val}%) is already adequate. Pumping is unnecessary and would incur superfluous electricity charges."
            )

    if water_availability == "Low":
        explanation_points.append(
            f"Regional water availability in Gujarat is LOW. The model applies a higher scarcity penalty (Rs. {water_cost_per_liter}/L), shifting the Bellman policy toward high water-conservation."
        )

    decision_explanation = " ".join(explanation_points)
    exec_time_ms = round((time.perf_counter() - start_time) * 1000, 3)

    return {
        "mode": "smart_irrigation",
        "crop_type": crop_type,
        "crop_stage": crop_stage,
        "soil_moisture": moist_val,
        "temperature": temp_val,
        "rain_forecast": "Rain expected" if rain_is_expected else "No rain expected",
        "water_availability": water_availability,
        "current_moisture_level": MOISTURE_LEVELS[current_m_idx]["name"],
        "current_rain_condition": RAIN_CONDITIONS[current_r_idx]["name"],
        "current_state_coords": [current_m_idx, current_r_idx],
        "recommended_action": current_recommendation["name"],
        "recommended_action_short": current_recommendation["short"],
        "pump_status": current_recommendation["pump"],
        "irrigation_volume_liters": current_recommendation["water_l"],
        "expected_state_value": current_state_val,
        "water_saved_liters": water_saved_l,
        "water_saved_pct": water_saved_pct,
        "electricity_saved_kwh": elec_saved_kwh,
        "decision_explanation": decision_explanation,
        "action_comparison": current_q_list,
        "moisture_labels": [m["name"] for m in MOISTURE_LEVELS],
        "rain_labels": [r["name"] for r in RAIN_CONDITIONS],
        "policy_grid": policy_matrix,
        "value_grid": values_matrix,
        "gamma": gamma,
        "converged_iteration": converged_iter,
        "iterations": converged_iter,
        "execution_time_ms": exec_time_ms,
        "history": history,
        # Backward-compatible fields expected by tests / older callers
        "rows": num_moisture,
        "cols": num_rain,
        "living_reward": living_reward,
        "final_values": values_matrix,
        "final_policy": policy_matrix,
    }


def run_value_iteration(
    gamma=0.9,
    living_reward=-0.04,
    prob_intended=0.8,
    max_iterations=25,
    crop_type="Cotton",
    soil_moisture=25.0,
    temperature=35.0,
    rain_forecast="No rain expected",
    water_availability="Medium",
    crop_stage="Flowering",
    mode="smart_irrigation"
):
    """
    Unified entry point for Value Iteration.
    Defaults to Smart Irrigation System (P10 syllabus real-life example).
    Supports grid-world mode when explicitly requested.
    """
    if mode == "grid":
        return _run_legacy_grid_value_iteration(gamma, living_reward, prob_intended, max_iterations)
    else:
        return run_smart_irrigation_value_iteration(
            crop_type=crop_type,
            soil_moisture=soil_moisture,
            temperature=temperature,
            rain_forecast=rain_forecast,
            water_availability=water_availability,
            crop_stage=crop_stage,
            gamma=gamma,
            max_iterations=max_iterations,
            living_reward=living_reward
        )


# ---------------------------------------------------------------------------
# Legacy Grid-World MDP (Retained for comparative research and tests)
# ---------------------------------------------------------------------------

GRID_ROWS = 3
GRID_COLS = 4
GRID_WALLS = {(1, 1)}
GRID_GOAL = (0, 3)
GRID_PIT = (1, 3)
GRID_TERMINALS = {GRID_GOAL, GRID_PIT}
GRID_ACTIONS = {"UP": (-1, 0), "DOWN": (1, 0), "LEFT": (0, -1), "RIGHT": (0, 1)}
GRID_PERP = {"UP": ["LEFT", "RIGHT"], "DOWN": ["LEFT", "RIGHT"], "LEFT": ["UP", "DOWN"], "RIGHT": ["UP", "DOWN"]}
GRID_ARROWS = {"UP": "^", "DOWN": "v", "LEFT": "<-", "RIGHT": "->"}


def _run_legacy_grid_value_iteration(gamma=0.9, living_reward=-0.04, prob_intended=0.8, max_iterations=20):
    start_time = time.perf_counter()
    prob_perp = (1.0 - prob_intended) / 2.0
    V = {(r, c): 1.0 if (r, c) == GRID_GOAL else (-1.0 if (r, c) == GRID_PIT else 0.0)
         for r in range(GRID_ROWS) for c in range(GRID_COLS)}
    converged_iter = max_iterations
    history = []

    def get_next(r, c, a):
        dr, dc = GRID_ACTIONS[a]
        nr, nc = r + dr, c + dc
        return (nr, nc) if 0 <= nr < GRID_ROWS and 0 <= nc < GRID_COLS and (nr, nc) not in GRID_WALLS else (r, c)

    for it in range(1, max_iterations + 1):
        V_new = dict(V)
        delta = 0.0
        for r in range(GRID_ROWS):
            for c in range(GRID_COLS):
                s = (r, c)
                if s in GRID_WALLS or s in GRID_TERMINALS:
                    continue
                best_val = max(
                    prob_intended * (living_reward + gamma * V[get_next(r, c, a)]) +
                    prob_perp * (living_reward + gamma * V[get_next(r, c, GRID_PERP[a][0])]) +
                    prob_perp * (living_reward + gamma * V[get_next(r, c, GRID_PERP[a][1])])
                    for a in GRID_ACTIONS
                )
                V_new[s] = best_val
                delta = max(delta, abs(V_new[s] - V[s]))
        V = V_new
        if delta < 1e-4:
            converged_iter = it
            break

    policy_grid = []
    for r in range(GRID_ROWS):
        row_pol = []
        for c in range(GRID_COLS):
            s = (r, c)
            if s in GRID_WALLS:
                row_pol.append("WALL")
            elif s == GRID_GOAL:
                row_pol.append("+1 GOAL")
            elif s == GRID_PIT:
                row_pol.append("-1 PIT")
            else:
                best_a = max(
                    GRID_ACTIONS,
                    key=lambda a: (
                        prob_intended * (living_reward + gamma * V[get_next(r, c, a)]) +
                        prob_perp * (living_reward + gamma * V[get_next(r, c, GRID_PERP[a][0])]) +
                        prob_perp * (living_reward + gamma * V[get_next(r, c, GRID_PERP[a][1])])
                    )
                )
                row_pol.append(GRID_ARROWS.get(best_a, best_a))
        policy_grid.append(row_pol)

    return {
        "mode": "grid",
        "rows": GRID_ROWS,
        "cols": GRID_COLS,
        "gamma": gamma,
        "living_reward": living_reward,
        "prob_intended": prob_intended,
        "converged_iteration": converged_iter,
        "execution_time_ms": round((time.perf_counter() - start_time) * 1000, 3),
        "final_values": [[round(V[(r, c)], 3) for c in range(GRID_COLS)] for r in range(GRID_ROWS)],
        "final_policy": policy_grid,
    }
