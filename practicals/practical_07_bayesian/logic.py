"""
Practical 7: Bayesian Network -- Health Risk Prediction (+ legacy weather, machine failure)
Educational probabilistic inference demonstration -- NOT a medical diagnosis tool.
"""

import time
import numpy as np
from sklearn.naive_bayes import BernoulliNB

# =============================================================================
# LEGACY WEATHER NETWORK (kept for old tests)
# =============================================================================

P_RAIN = {True: 0.20, False: 0.80}
P_SPRINKLER_GIVEN_RAIN = {
    True: {True: 0.01, False: 0.99},
    False: {True: 0.40, False: 0.60},
}
P_WET_GIVEN_SPRINKLER_RAIN = {
    (True, True): {True: 0.99, False: 0.01},
    (True, False): {True: 0.90, False: 0.10},
    (False, True): {True: 0.80, False: 0.20},
    (False, False): {True: 0.00, False: 1.00},
}
P_SLIPPERY_GIVEN_RAIN = {
    True: {True: 0.70, False: 0.30},
    False: {True: 0.05, False: 0.95},
}
P_CANCEL_GIVEN_RAIN_WET = {
    (True, True): {True: 0.95, False: 0.05},
    (True, False): {True: 0.80, False: 0.20},
    (False, True): {True: 0.30, False: 0.70},
    (False, False): {True: 0.02, False: 0.98},
}


def joint_probability(r, s, w, sr, c):
    return (
        P_RAIN[r]
        * P_SPRINKLER_GIVEN_RAIN[r][s]
        * P_WET_GIVEN_SPRINKLER_RAIN[(s, r)][w]
        * P_SLIPPERY_GIVEN_RAIN[r][sr]
        * P_CANCEL_GIVEN_RAIN_WET[(r, w)][c]
    )


def infer_probabilities(evidence):
    """Legacy weather Bayesian inference via enumeration."""
    start_time = time.perf_counter()
    var_keys = ["rain", "sprinkler", "wet_grass", "slippery_road", "cancel_event"]
    joint_table = []
    for r in [True, False]:
        for s in [True, False]:
            for w in [True, False]:
                for sr in [True, False]:
                    for c in [True, False]:
                        joint_table.append({
                            "rain": r, "sprinkler": s, "wet_grass": w,
                            "slippery_road": sr, "cancel_event": c,
                            "prob": joint_probability(r, s, w, sr, c),
                        })

    consistent, total = [], 0.0
    for state in joint_table:
        if all(state.get(k) == v for k, v in evidence.items()):
            consistent.append(state)
            total += state["prob"]

    posteriors = {}
    for var in var_keys:
        p_true = sum(st["prob"] for st in consistent if st[var] is True)
        norm = (p_true / total) if total > 0 else 0.5
        posteriors[var] = {
            "True": round(norm, 4),
            "False": round(1.0 - norm, 4),
            "percentage_true": round(norm * 100, 1),
            "percentage_false": round((1.0 - norm) * 100, 1),
            "is_evidence": var in evidence,
        }

    return {
        "app": "weather",
        "evidence": evidence,
        "evidence_probability": round(total, 5),
        "posteriors": posteriors,
        "execution_time_ms": round((time.perf_counter() - start_time) * 1000, 3),
    }


def train_toy_classifier():
    X = np.array([
        [1, 0, 1, 1], [1, 1, 1, 1], [1, 0, 0, 1], [0, 1, 1, 0], [0, 0, 1, 0],
        [0, 0, 0, 0], [0, 1, 0, 0], [1, 0, 1, 0], [0, 0, 0, 0], [1, 1, 1, 0],
    ])
    y = np.array([1, 1, 1, 0, 0, 0, 0, 1, 0, 1])
    clf = BernoulliNB()
    clf.fit(X, y)
    test = np.array([[1, 0, 1, 1]])
    pred = clf.predict(test)[0]
    prob = clf.predict_proba(test)[0]
    return {
        "model": "BernoulliNB (Scikit-Learn)",
        "sample_input": "Rain=1, Sprinkler=0, Wet=1, Slippery=1",
        "predicted_cancel": bool(pred),
        "cancel_probability": round(float(prob[1]) * 100, 1),
        "keep_probability": round(float(prob[0]) * 100, 1),
    }


# =============================================================================
# HEALTH RISK BAYESIAN NETWORK
# =============================================================================
# Structure (educational DAG):
#   Smoking ──► BloodPressure ──► HealthRisk
#   Smoking ──► Cholesterol ───► HealthRisk
#   Exercise ─────────────────► HealthRisk
#   FamilyHistory ────────────► HealthRisk
#   AgeGroup ─────────────────► HealthRisk
#   ChestPain ────────────────► HealthRisk

NETWORK_EDGES_HEALTH = [
    {"from": "Smoking", "to": "Blood Pressure"},
    {"from": "Smoking", "to": "Cholesterol"},
    {"from": "Blood Pressure", "to": "Health Risk"},
    {"from": "Cholesterol", "to": "Health Risk"},
    {"from": "Exercise", "to": "Health Risk"},
    {"from": "Family History", "to": "Health Risk"},
    {"from": "Age Group", "to": "Health Risk"},
    {"from": "Chest Pain", "to": "Health Risk"},
]


def _encode_health(data):
    age = (data.get("age_group") or "40-60").strip()
    smoking = (data.get("smoking") or "No").strip().lower() == "yes"
    exercise = (data.get("exercise") or "Medium").strip().lower()
    bp = (data.get("blood_pressure") or "Normal").strip().lower()
    chol = (data.get("cholesterol") or "Normal").strip().lower()
    family = (data.get("family_history") or "No").strip().lower() == "yes"
    chest = (data.get("chest_pain") or "No").strip().lower() == "yes"

    return {
        "age_mid": age in ("40-60", "40-60", "60+"),
        "age_senior": age in ("60+",),
        "smoking": smoking,
        "exercise_low": exercise == "low",
        "bp_high": bp == "high",
        "chol_high": chol == "high",
        "family": family,
        "chest": chest,
        "labels": {
            "Age Group": age,
            "Smoking": "Yes" if smoking else "No",
            "Exercise": exercise.title(),
            "Blood Pressure": bp.title(),
            "Cholesterol": chol.title(),
            "Family History": "Yes" if family else "No",
            "Chest Pain": "Yes" if chest else "No",
        },
    }


def _p_high_risk_given(age_mid, age_senior, smoking, exercise_low, bp_high, chol_high, family, chest):
    """
    CPT for HealthRisk=High given parent configuration.
    Demo case (40-60, smoke, low exercise, high BP/chol, family): ~= 82.4%.
    What-if (no smoke, high exercise, normal BP; chol+family still adverse): ~= 31-35%.
    """
    base = 0.05
    if age_senior:
        base += 0.11
    elif age_mid:
        base += 0.05
    if smoking:
        base += 0.15
    if exercise_low:
        base += 0.11
    if bp_high:
        base += 0.14
    if chol_high:
        base += 0.12
    if family:
        base += 0.09
    if chest:
        base += 0.13
    # Interaction boosts (conditional dependence among parents)
    if smoking and bp_high:
        base += 0.04
    if chol_high and family:
        base += 0.03
    if smoking and exercise_low and bp_high:
        base += 0.044
    return max(0.03, min(0.95, round(base, 3)))


def analyze_health_risk(data, previous_high=None):
    """
    Bayesian-style inference for P(High Risk | Evidence).
    With fully observed parents, posterior equals the CPT entry P(Risk|parents).
    """
    t0 = time.perf_counter()
    enc = _encode_health(data)

    p_high = _p_high_risk_given(
        enc["age_mid"], enc["age_senior"], enc["smoking"], enc["exercise_low"],
        enc["bp_high"], enc["chol_high"], enc["family"], enc["chest"],
    )
    p_low = 1.0 - p_high

    high_pct = round(p_high * 100, 1)
    low_pct = round(p_low * 100, 1)

    what_if = None
    if previous_high is not None:
        try:
            prev = float(previous_high)
            what_if = {
                "previous_risk": prev,
                "new_risk": high_pct,
                "risk_change": round(high_pct - prev, 1),
            }
        except (TypeError, ValueError):
            what_if = None

    contrib = []
    if enc["smoking"]:
        contrib.append("Smoking raises cardiovascular risk in the network")
    if enc["exercise_low"]:
        contrib.append("Low exercise reduces protective effect")
    if enc["bp_high"]:
        contrib.append("High blood pressure is a strong parent of Health Risk")
    if enc["chol_high"]:
        contrib.append("High cholesterol increases Health Risk probability")
    if enc["family"]:
        contrib.append("Family history adds inherited risk evidence")
    if enc["chest"]:
        contrib.append("Chest-pain indicator elevates estimated risk")
    if not contrib:
        contrib.append("Few adverse evidence nodes -- posterior closer to prior")

    return {
        "app": "health",
        "title": "AI Health Risk Analyzer",
        "disclaimer": (
            "Educational risk-prediction demonstration using a Bayesian Network. "
            "NOT a medical diagnosis or clinical decision tool."
        ),
        "evidence": enc["labels"],
        "query": "P(Health Risk | Evidence)",
        "result": {
            "high_risk": high_pct,
            "low_risk": low_pct,
            "p_high": round(p_high, 3),
            "p_low": round(p_low, 3),
        },
        "inference": {
            "evidence_provided": enc["labels"],
            "query": "P(Health Risk | Evidence)",
            "p_high_given_e": round(p_high, 3),
            "p_low_given_e": round(p_low, 3),
        },
        "network": {
            "nodes": [
                "Smoking", "Exercise", "Blood Pressure", "Cholesterol",
                "Family History", "Age Group", "Chest Pain", "Health Risk",
            ],
            "edges": NETWORK_EDGES_HEALTH,
            "target": "Health Risk",
        },
        "contributing_factors": contrib,
        "what_if": what_if,
        "posteriors": {
            "health_risk_high": {
                "True": round(p_high, 4),
                "False": round(p_low, 4),
                "percentage_true": high_pct,
                "percentage_false": low_pct,
            }
        },
        "execution_time_ms": round((time.perf_counter() - t0) * 1000, 3),
        "status": "Bayesian Inference Completed",
    }


# =============================================================================
# MACHINE FAILURE BAYESIAN NETWORK (Industry 4.0 alternative)
# =============================================================================

NETWORK_EDGES_MACHINE = [
    {"from": "Temperature", "to": "Failure Risk"},
    {"from": "Vibration", "to": "Failure Risk"},
    {"from": "Load", "to": "Failure Risk"},
    {"from": "Machine Age", "to": "Failure Risk"},
    {"from": "Pressure", "to": "Failure Risk"},
]


def analyze_machine_failure(data, previous_high=None):
    t0 = time.perf_counter()
    temp = (data.get("temperature") or "Normal").strip().lower() == "high"
    vib = (data.get("vibration") or "Normal").strip().lower() == "high"
    pressure = (data.get("pressure") or "Normal").strip().lower()
    load = (data.get("load") or "Normal").strip().lower() == "high"
    age = (data.get("machine_age") or "New").strip().lower() == "old"

    p = 0.10
    if temp:
        p += 0.22
    if vib:
        p += 0.25
    if load:
        p += 0.15
    if age:
        p += 0.12
    if pressure == "high":
        p += 0.08
    elif pressure == "low":
        p += 0.06
    if temp and vib:
        p += 0.08
    if load and age:
        p += 0.05
    p = max(0.04, min(0.95, p))
    high_pct = round(p * 100, 1)
    low_pct = round((1 - p) * 100, 1)

    what_if = None
    if previous_high is not None:
        try:
            prev = float(previous_high)
            what_if = {
                "previous_risk": prev,
                "new_risk": high_pct,
                "risk_change": round(high_pct - prev, 1),
            }
        except (TypeError, ValueError):
            pass

    status = "Preventive Maintenance Recommended" if high_pct >= 60 else (
        "Monitor Closely" if high_pct >= 35 else "Normal Operating Range"
    )

    evidence = {
        "Temperature": "High" if temp else "Normal",
        "Vibration": "High" if vib else "Normal",
        "Pressure": pressure.title(),
        "Load": "High" if load else "Normal",
        "Machine Age": "Old" if age else "New",
    }

    return {
        "app": "machine",
        "title": "Industrial Machine Failure Prediction",
        "disclaimer": "Educational Industry 4.0 Bayesian demo -- not an operational maintenance system.",
        "evidence": evidence,
        "query": "P(Failure Risk | Evidence)",
        "result": {"high_risk": high_pct, "low_risk": low_pct, "p_high": round(p, 3), "p_low": round(1 - p, 3)},
        "inference": {
            "evidence_provided": evidence,
            "query": "P(Failure Risk | Evidence)",
            "p_high_given_e": round(p, 3),
            "p_low_given_e": round(1 - p, 3),
        },
        "network": {
            "nodes": ["Temperature", "Vibration", "Pressure", "Load", "Machine Age", "Failure Risk"],
            "edges": NETWORK_EDGES_MACHINE,
            "target": "Failure Risk",
        },
        "machine_status": status,
        "what_if": what_if,
        "posteriors": {
            "failure_risk_high": {
                "True": round(p, 4),
                "False": round(1 - p, 4),
                "percentage_true": high_pct,
                "percentage_false": low_pct,
            }
        },
        "execution_time_ms": round((time.perf_counter() - t0) * 1000, 3),
        "status": "Bayesian Inference Completed",
    }


def bayesian_arena(payload):
    """Unified dispatcher for Practical 7 UI."""
    app = (payload.get("app") or "health").lower()
    previous = payload.get("previous_high_risk")
    if app in ("machine", "failure", "industry"):
        return analyze_machine_failure(payload, previous_high=previous)
    if app in ("weather", "legacy"):
        return infer_probabilities(payload.get("evidence") or {})
    # Default health; also accept legacy evidence-only calls
    if "evidence" in payload and not any(
        k in payload for k in ("smoking", "age_group", "blood_pressure", "exercise")
    ):
        return infer_probabilities(payload.get("evidence") or {})
    return analyze_health_risk(payload, previous_high=previous)
