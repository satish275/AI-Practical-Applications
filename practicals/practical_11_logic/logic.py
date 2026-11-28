"""
Practical 11: AI-Based Crop Disease Advisory & Farming Rule Reasoning System
=============================================================================
Syllabus: Represent a real-world problem using propositional logic or
          first-order logic and perform logical inference to derive conclusions
          using an AI reasoning approach.

Domain: Smart Agricultural Advisory for Gujarat Farmers (Cotton, Groundnut, Wheat)
Inference Approaches:
  1. Forward Chaining on Horn Clauses using Modus Ponens
  2. First-Order Logic (FOL) Universal Instantiation & Ground Substitution
  3. SymPy Resolution Refutation Proof (CNF conversion & Contradiction)
"""

import time
import sympy
from sympy.logic.boolalg import to_cnf


# ==============================================================================
# 1. Propositional & Predicate Knowledge Representation
# ==============================================================================
PROPOSITIONS_MAP = {
    # Base Observable Symptoms (Facts entered by Farmer)
    "LEAF_SPOTS": {
        "name": "Leaf Spots Present",
        "symbol": "P",
        "fol_pred": "LeafSpots(x)",
        "category": "Observable Symptom",
        "desc": "Brown/necrotic lesions or spots observed on leaves"
    },
    "HIGH_HUMIDITY": {
        "name": "High Humidity (>=80%)",
        "symbol": "H",
        "fol_pred": "HighHumidity(x)",
        "category": "Observable Symptom",
        "desc": "Ambient atmospheric humidity is high, creating condensation"
    },
    "LEAF_YELLOWING": {
        "name": "Leaf Yellowing / Chlorosis",
        "symbol": "Y",
        "fol_pred": "LeafYellowing(x)",
        "category": "Observable Symptom",
        "desc": "Loss of chlorophyll causing yellow discoloration of leaves"
    },
    "WATERLOGGED": {
        "name": "Waterlogged Soil",
        "symbol": "W",
        "fol_pred": "Waterlogged(x)",
        "category": "Observable Symptom",
        "desc": "Soil is saturated with standing water restricting root oxygen"
    },
    "INSECTS_VISIBLE": {
        "name": "Insects / Pests Visible",
        "symbol": "I",
        "fol_pred": "InsectsVisible(x)",
        "category": "Observable Symptom",
        "desc": "Sucking pests, whiteflies, jassids, or aphids spotted on foliage"
    },
    "LEAF_CURLING": {
        "name": "Leaf Curling / Upward Roll",
        "symbol": "C",
        "fol_pred": "LeafCurling(x)",
        "category": "Observable Symptom",
        "desc": "Leaves curling upwards, thickening or wrinkling"
    },
    "POWDERY_RESIDUE": {
        "name": "White Powdery Residue",
        "symbol": "M",
        "fol_pred": "PowderyResidue(x)",
        "category": "Observable Symptom",
        "desc": "White talcum-like fungal spores visible on leaf surfaces"
    },

    # Inferred Diagnoses & Derived Advisories (Consequents)
    "INSPECT_LEAVES": {
        "name": "Inspect Leaves with Hand Lens",
        "symbol": "L",
        "fol_pred": "InspectLeaves(x)",
        "category": "Immediate Action",
        "desc": "Closely inspect leaf undersides and margin halos with 10x lens"
    },
    "FUNGAL_RISK": {
        "name": "Flag Fungal Disease Risk (Blight / Cercospora)",
        "symbol": "R",
        "fol_pred": "FungalRisk(x)",
        "category": "Pathological Risk",
        "desc": "High risk of fungal leaf spot or blight infection requiring monitoring"
    },
    "POWDERY_MILDEW_ALERT": {
        "name": "Powdery Mildew Alert",
        "symbol": "PM",
        "fol_pred": "PowderyMildewAlert(x)",
        "category": "Pathological Risk",
        "desc": "Alert: Active powdery mildew fungal spread detected on canopy"
    },
    "ROOT_ROT_RISK": {
        "name": "Root Rot & Anaerobic Stress Danger",
        "symbol": "RR",
        "fol_pred": "RootRotRisk(x)",
        "category": "Soil / Root Health",
        "desc": "Stagnant moisture depriving roots of oxygen; high risk of root rot"
    },
    "ISOLATE_DRAIN": {
        "name": "Dig Field Drainage Furrows",
        "symbol": "DF",
        "fol_pred": "DrainField(x)",
        "category": "Field Action",
        "desc": "Evacuate standing water immediately to restore aeration to root zone"
    },
    "PEST_INFESTATION": {
        "name": "Sucking Pest Infestation Confirmed",
        "symbol": "PI",
        "fol_pred": "PestInfestation(x)",
        "category": "Entomological Risk",
        "desc": "Foliage damage confirms active sucking insect colony"
    },
    "VIRAL_VECTOR_RISK": {
        "name": "Cotton Leaf Curl Virus (CLCuV) Risk",
        "symbol": "VR",
        "fol_pred": "ViralVectorRisk(x)",
        "category": "Viral Risk",
        "desc": "Whitefly transmission of leaf curl virus vector suspected"
    },
    "APPLY_NEEM_BIO": {
        "name": "Apply Organic Neem Bio-Spray (NSKE 5%)",
        "symbol": "NB",
        "fol_pred": "ApplyNeemBio(x)",
        "category": "IPM Advisory",
        "desc": "Spray organic neem kernel extract (5%) to deter insects and repel vectors"
    },
    "EXPERT_CONSULT": {
        "name": "Consult KVK / Agricultural Extension Expert",
        "symbol": "EX",
        "fol_pred": "ExpertConsult(x)",
        "category": "Escalation Advisory",
        "desc": "Escalate to university plant pathologist before applying chemical fungicides"
    },

    # Backward compatibility aliases for legacy university course test suite
    "P_PYTHON": {"name": "Passed Python", "symbol": "PY", "fol_pred": "PassedPython(x)", "category": "Legacy", "desc": "Legacy course fact"},
    "P_MATH": {"name": "Passed Discrete Math", "symbol": "MA", "fol_pred": "PassedMath(x)", "category": "Legacy", "desc": "Legacy course fact"},
    "P_DS": {"name": "Passed Data Structures", "symbol": "DS", "fol_pred": "PassedDS(x)", "category": "Legacy", "desc": "Legacy course fact"},
    "P_CREDITS": {"name": "Credits >= 60", "symbol": "CR", "fol_pred": "CreditsOver60(x)", "category": "Legacy", "desc": "Legacy course fact"},
    "P_FEES": {"name": "Fees Cleared", "symbol": "FE", "fol_pred": "FeesCleared(x)", "category": "Legacy", "desc": "Legacy course fact"},
    "E_AI": {"name": "Eligible for Advanced AI", "symbol": "EAI", "fol_pred": "EligibleAI(x)", "category": "Legacy", "desc": "Legacy course query"},
    "E_DS": {"name": "Eligible for Data Science", "symbol": "EDS", "fol_pred": "EligibleDS(x)", "category": "Legacy", "desc": "Legacy course query"},
    "E_HONORS": {"name": "Awarded Honors", "symbol": "EHN", "fol_pred": "AwardedHonors(x)", "category": "Legacy", "desc": "Legacy course query"},
}


# ==============================================================================
# 2. Agricultural Knowledge Base Horn Clauses
# ==============================================================================
FARMING_KNOWLEDGE_RULES = [
    {
        "id": "RULE_1",
        "title": "Leaf Spot Inspection Rule",
        "antecedents": ["LEAF_SPOTS"],
        "consequent": "INSPECT_LEAVES",
        "prop_formula": "P -> L",
        "fol_formula": "∀x [ LeafSpots(x) -> InspectLeaves(x) ]",
        "explanation": "If leaf spots are visible on the plant, inspect affected leaves closely with a hand lens."
    },
    {
        "id": "RULE_2",
        "title": "Fungal Disease Risk Rule",
        "antecedents": ["LEAF_SPOTS", "HIGH_HUMIDITY"],
        "consequent": "FUNGAL_RISK",
        "prop_formula": "(P ∧ H) -> R",
        "fol_formula": "∀x [ (LeafSpots(x) ∧ HighHumidity(x)) -> FungalRisk(x) ]",
        "explanation": "If leaf spots are present and ambient humidity is high, flag possible fungal blight risk for further assessment."
    },
    {
        "id": "RULE_3",
        "title": "Powdery Mildew Fungal Rule",
        "antecedents": ["POWDERY_RESIDUE", "HIGH_HUMIDITY"],
        "consequent": "POWDERY_MILDEW_ALERT",
        "prop_formula": "(M ∧ H) -> PM",
        "fol_formula": "∀x [ (PowderyResidue(x) ∧ HighHumidity(x)) -> PowderyMildewAlert(x) ]",
        "explanation": "If white powdery residue is present in high humidity, flag active powdery mildew infection."
    },
    {
        "id": "RULE_4",
        "title": "Root Rot & Anaerobic Stress Rule",
        "antecedents": ["LEAF_YELLOWING", "WATERLOGGED"],
        "consequent": "ROOT_ROT_RISK",
        "prop_formula": "(Y ∧ W) -> RR",
        "fol_formula": "∀x [ (LeafYellowing(x) ∧ Waterlogged(x)) -> RootRotRisk(x) ]",
        "explanation": "If leaves are yellowing under waterlogged soil, infer severe root rot and anaerobic suffocation risk."
    },
    {
        "id": "RULE_5",
        "title": "Drainage Intervention Rule",
        "antecedents": ["ROOT_ROT_RISK"],
        "consequent": "ISOLATE_DRAIN",
        "prop_formula": "RR -> DF",
        "fol_formula": "∀x [ RootRotRisk(x) -> DrainField(x) ]",
        "explanation": "If root rot risk is flagged, immediately dig field drainage furrows to evacuate standing water."
    },
    {
        "id": "RULE_6",
        "title": "Sucking Pest Infestation Rule",
        "antecedents": ["INSECTS_VISIBLE", "LEAF_CURLING"],
        "consequent": "PEST_INFESTATION",
        "prop_formula": "(I ∧ C) -> PI",
        "fol_formula": "∀x [ (InsectsVisible(x) ∧ LeafCurling(x)) -> PestInfestation(x) ]",
        "explanation": "If insects are visible and leaves are curling upward, infer sucking pest infestation."
    },
    {
        "id": "RULE_7",
        "title": "Leaf Curl Viral Vector Risk Rule",
        "antecedents": ["PEST_INFESTATION", "LEAF_YELLOWING"],
        "consequent": "VIRAL_VECTOR_RISK",
        "prop_formula": "(PI ∧ Y) -> VR",
        "fol_formula": "∀x [ (PestInfestation(x) ∧ LeafYellowing(x)) -> ViralVectorRisk(x) ]",
        "explanation": "If pest infestation is present along with leaf chlorosis, infer high risk of Cotton Leaf Curl Virus (CLCuV)."
    },
    {
        "id": "RULE_8",
        "title": "Bio-Pesticide Neem Spray Advisory",
        "antecedents": ["PEST_INFESTATION"],
        "consequent": "APPLY_NEEM_BIO",
        "prop_formula": "PI -> NB",
        "fol_formula": "∀x [ PestInfestation(x) -> ApplyNeemBio(x) ]",
        "explanation": "If sucking pest infestation is confirmed, advise application of organic Neem seed extract (NSKE 5%)."
    },
    {
        "id": "RULE_9",
        "title": "Expert Escalation on Fungal Risk",
        "antecedents": ["FUNGAL_RISK"],
        "consequent": "EXPERT_CONSULT",
        "prop_formula": "R -> EX",
        "fol_formula": "∀x [ FungalRisk(x) -> ExpertConsult(x) ]",
        "explanation": "If fungal disease risk is flagged, recommend agricultural university/KVK expert consultation before chemical spray."
    },
    {
        "id": "RULE_10",
        "title": "Expert Escalation on Viral Risk",
        "antecedents": ["VIRAL_VECTOR_RISK"],
        "consequent": "EXPERT_CONSULT",
        "prop_formula": "VR -> EX",
        "fol_formula": "∀x [ ViralVectorRisk(x) -> ExpertConsult(x) ]",
        "explanation": "If viral vector risk is established, recommend immediate plant pathologist inspection."
    },
    {
        "id": "RULE_11",
        "title": "Expert Escalation on Root Rot Danger",
        "antecedents": ["ROOT_ROT_RISK"],
        "consequent": "EXPERT_CONSULT",
        "prop_formula": "RR -> EX",
        "fol_formula": "∀x [ RootRotRisk(x) -> ExpertConsult(x) ]",
        "explanation": "If root rot danger is present, consult an agronomist for soil fungicidal treatment."
    },

    # Legacy Rules for Backward Compatibility
    {
        "id": "RULE_LEGACY_1",
        "title": "Course Prerequisite Rule 1",
        "antecedents": ["P_PYTHON", "P_MATH"],
        "consequent": "E_AI",
        "prop_formula": "(PY ∧ MA) -> EAI",
        "fol_formula": "∀x [ (PassedPython(x) ∧ PassedMath(x)) -> EligibleAI(x) ]",
        "explanation": "If student passed Python and Math, then eligible for AI."
    },
    {
        "id": "RULE_LEGACY_2",
        "title": "Course Prerequisite Rule 2",
        "antecedents": ["E_AI", "P_DS"],
        "consequent": "E_DS",
        "prop_formula": "(EAI ∧ DS) -> EDS",
        "fol_formula": "∀x [ (EligibleAI(x) ∧ PassedDS(x)) -> EligibleDS(x) ]",
        "explanation": "If student eligible for AI and passed DS, then eligible for Data Science."
    },
    {
        "id": "RULE_LEGACY_3",
        "title": "Course Prerequisite Rule 3",
        "antecedents": ["E_DS", "P_CREDITS", "P_FEES"],
        "consequent": "E_HONORS",
        "prop_formula": "(EDS ∧ CR ∧ FE) -> EHN",
        "fol_formula": "∀x [ (EligibleDS(x) ∧ Credits(x) ∧ Fees(x)) -> AwardedHonors(x) ]",
        "explanation": "If student eligible for DS, completed credits, and cleared fees, award Honors."
    }
]


# ==============================================================================
# 3. Method 1: Forward Chaining Inference (Modus Ponens + FOL Unification)
# ==============================================================================
def forward_chaining_crop_advisory(asserted_facts, query="FUNGAL_RISK", field_name="Field_A"):
    """
    Executes Forward Chaining on Horn Clauses:
    Iteratively finds rules whose antecedents are subsets of working memory facts,
    applies Modus Ponens, substitutes universal variable x -> field_name,
    and derives new conclusions.
    """
    start_time = time.perf_counter()
    known_facts = set(asserted_facts)
    fired_rule_ids = set()
    inference_trace = []
    step_num = 0

    changed = True
    while changed:
        changed = False
        for rule in FARMING_KNOWLEDGE_RULES:
            if rule["id"] in fired_rule_ids:
                continue

            antecedents = rule["antecedents"]
            consequent = rule["consequent"]

            # Modus Ponens check: are all antecedents in known_facts?
            if all(ant in known_facts for ant in antecedents):
                step_num += 1
                known_facts.add(consequent)
                fired_rule_ids.add(rule["id"])
                changed = True

                # FOL Ground Substitution: instantiate x -> field_name
                fol_instantiation = rule["fol_formula"].replace("∀x [ ", "").replace(" ]", "").replace("(x)", f"({field_name})")

                inference_trace.append({
                    "step": step_num,
                    "rule_id": rule["id"],
                    "rule_title": rule["title"],
                    "rule_prop": rule["prop_formula"],
                    "rule_fol": rule["fol_formula"],
                    "ground_instance": fol_instantiation,
                    "antecedents_satisfied": [PROPOSITIONS_MAP.get(a, {}).get("name", a) for a in antecedents],
                    "derived_key": consequent,
                    "derived_fact": PROPOSITIONS_MAP.get(consequent, {}).get("name", consequent),
                    "category": PROPOSITIONS_MAP.get(consequent, {}).get("category", "Derived Advisory"),
                    "explanation": rule["explanation"]
                })

                if consequent == query:
                    break  # Target query reached

    is_query_proven = query in known_facts
    exec_time_ms = round((time.perf_counter() - start_time) * 1000, 3)

    # Separate base symptoms from derived conclusions
    derived_only = [f for f in known_facts if f not in asserted_facts]

    return {
        "engine": "Forward Chaining (Modus Ponens & FOL Instantiation)",
        "field_name": field_name,
        "query": query,
        "query_desc": PROPOSITIONS_MAP.get(query, {}).get("name", query),
        "is_proven": is_query_proven,
        "total_derived_facts": len(derived_only),
        "derived_conclusions": [
            {
                "id": k,
                "name": PROPOSITIONS_MAP.get(k, {}).get("name", k),
                "category": PROPOSITIONS_MAP.get(k, {}).get("category", "Advisory"),
                "desc": PROPOSITIONS_MAP.get(k, {}).get("desc", ""),
                "fol_ground": PROPOSITIONS_MAP.get(k, {}).get("fol_pred", "").replace("(x)", f"({field_name})")
            }
            for k in derived_only
        ],
        "all_known_facts": list(known_facts),
        "inference_steps": inference_trace,
        "rules_fired_count": len(fired_rule_ids),
        "execution_time_ms": exec_time_ms
    }


# ==============================================================================
# 4. Method 2: SymPy Resolution Refutation Proof
# ==============================================================================
def sympy_crop_resolution_proof(asserted_facts, query="FUNGAL_RISK"):
    """
    Resolution Refutation using SymPy Boolean Logic:
    Builds KB formula & Not(Query). Converts to Conjunctive Normal Form (CNF).
    Tests for unsatisfiability (contradiction -> empty clause).
    If unsatisfiable, Query is a formal logical theorem!
    """
    start_time = time.perf_counter()

    # Create SymPy symbols for all propositions
    syms = {k: sympy.symbols(k) for k in PROPOSITIONS_MAP}

    kb_clauses = []
    # Add rules into Knowledge Base
    for r in FARMING_KNOWLEDGE_RULES:
        if len(r["antecedents"]) == 1:
            ant_expr = syms[r["antecedents"][0]]
        else:
            ant_expr = sympy.And(*[syms[a] for a in r["antecedents"]])
        cons_expr = syms[r["consequent"]]
        kb_clauses.append(sympy.Implies(ant_expr, cons_expr))

    # Add asserted farmer facts
    for f in asserted_facts:
        if f in syms:
            kb_clauses.append(syms[f])

    kb = sympy.And(*kb_clauses)
    query_sym = syms.get(query, sympy.symbols(query))

    # Resolution Refutation: KB & Not(Query) must derive a Contradiction (False)
    refutation_formula = sympy.And(kb, ~query_sym)
    cnf_formula = to_cnf(refutation_formula)
    is_satisfiable = sympy.satisfiable(cnf_formula)
    is_proven = (is_satisfiable is False)

    exec_time_ms = round((time.perf_counter() - start_time) * 1000, 3)

    return {
        "engine": "SymPy Resolution Refutation",
        "query": query,
        "query_desc": PROPOSITIONS_MAP.get(query, {}).get("name", query),
        "is_proven": is_proven,
        "cnf_formula": str(cnf_formula),
        "refutation_status": (
            "Contradiction derived (Empty clause ⊥) -> Query is a Mathematically Proven Theorem!"
            if is_proven
            else "Satisfiable truth assignment exists -> Query cannot be proven from current facts alone"
        ),
        "execution_time_ms": exec_time_ms
    }


# ==============================================================================
# 5. High-Level Agricultural Reasoning Dispatcher
# ==============================================================================
def run_logic_reasoning(selected_facts=None, query="FUNGAL_RISK", field_name="Field_A", crop_type="Cotton"):
    """
    Main entry point for Practical 11 AI Reasoning:
    Returns both Forward Chaining trace and SymPy Resolution Refutation proof,
    along with visual telemetry and natural language advisory explanation.
    """
    if selected_facts is None:
        selected_facts = ["LEAF_SPOTS", "HIGH_HUMIDITY"]

    # Normalize query default
    if not query:
        query = "FUNGAL_RISK"

    # Run Forward Chaining inference
    fc_result = forward_chaining_crop_advisory(selected_facts, query=query, field_name=field_name)

    # Run SymPy Resolution Refutation proof
    res_result = sympy_crop_resolution_proof(selected_facts, query=query)

    # Synthesize Natural Language Agricultural Advisory
    advisory_recommendations = []
    risk_level = "HEALTHY"

    derived_keys = [c["id"] for c in fc_result["derived_conclusions"]]

    if "VIRAL_VECTOR_RISK" in derived_keys or "ROOT_ROT_RISK" in derived_keys:
        risk_level = "HIGH_ALERT"
    elif "FUNGAL_RISK" in derived_keys or "POWDERY_MILDEW_ALERT" in derived_keys or "PEST_INFESTATION" in derived_keys:
        risk_level = "WARNING"
    elif len(derived_keys) > 0:
        risk_level = "MONITORING"

    if "FUNGAL_RISK" in derived_keys:
        advisory_recommendations.append(
            f"Fungal disease risk identified in {field_name} ({crop_type}). High ambient humidity provides optimal incubation. Monitor closely."
        )
    if "POWDERY_MILDEW_ALERT" in derived_keys:
        advisory_recommendations.append(
            "Powdery mildew fungal spores detected on canopy. Ensure adequate row spacing for ventilation."
        )
    if "ROOT_ROT_RISK" in derived_keys:
        advisory_recommendations.append(
            "Root rot danger detected due to soil waterlogging and foliar chlorosis. Dig drainage furrows immediately."
        )
    if "APPLY_NEEM_BIO" in derived_keys:
        advisory_recommendations.append(
            "Apply organic Neem Seed Kernel Extract (NSKE 5%) bio-pesticide to suppress early sucking pests."
        )
    if "EXPERT_CONSULT" in derived_keys:
        advisory_recommendations.append(
            "Formal escalation triggered: Consult your local Krishi Vigyan Kendra (KVK) or agricultural university extension officer."
        )

    if not advisory_recommendations:
        advisory_recommendations.append(
            f"Field {field_name} ({crop_type}): No pathological rules triggered. Crop appears healthy and stress-free."
        )

    return {
        "field_name": field_name,
        "crop_type": crop_type,
        "asserted_facts": selected_facts,
        "query": query,
        "query_desc": PROPOSITIONS_MAP.get(query, {}).get("name", query),
        "risk_level": risk_level,
        "advisory_summary": " ".join(advisory_recommendations),
        "propositions_map": PROPOSITIONS_MAP,
        "knowledge_rules": [
            r for r in FARMING_KNOWLEDGE_RULES if not r["id"].startswith("RULE_LEGACY")
        ],
        "forward_chaining": fc_result,
        "resolution": res_result
    }
