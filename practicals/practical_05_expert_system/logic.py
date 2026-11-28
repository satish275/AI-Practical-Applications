"""
Practical 5: AI Decision Arena -- Rule-Based Expert Systems
1) Loan Eligibility Advisor
2) Traffic Signal Decision System
3) Machine Maintenance Decision System
(+ legacy IT Help Desk for backward compatibility)
"""

# =============================================================================
# LEGACY: IT Help Desk (kept for old tests / non-UI demos)
# =============================================================================

SYMPTOMS_CATALOG = {
    "power_led_off": "Power LED is completely OFF",
    "no_fan_noise": "No fan or mechanical noise upon power press",
    "power_led_on": "Power LED is ON",
    "display_black": "Display screen remains completely black/blank",
    "beeping_sound": "Continuous or pulsed beeps from motherboard buzzer",
    "no_beeping": "No beeping sound heard from motherboard",
    "wifi_connected": "Wi-Fi shows connected status",
    "ip_169_254": "IP address starts with 169.254.x.x (APIPA)",
    "can_ping_8888": "Terminal can successfully ping 8.8.8.8 (Internet IP)",
    "browser_cant_resolve": "Web browser gives DNS_PROBE_FINISHED_NXDOMAIN",
    "fan_loud": "Cooling fans running at maximum RPM continuously",
    "cpu_throttling": "CPU frequency heavily throttled under light load",
    "clicking_noise": "Repetitive mechanical clicking sound from storage bay",
    "os_boot_loop": "Operating system reboots repeatedly before desktop loads",
    "router_lights_red": "Internet / WAN indicator on router is solid red",
}

RULES_DATABASE = [
    {
        "id": "R1", "name": "Power Supply Failure",
        "conditions": ["power_led_off", "no_fan_noise"],
        "conclusion": "Faulty Power Supply Unit (PSU) or Disconnected Power Cable",
        "severity": "High",
        "recommendation": "1. Verify wall socket power.\n2. Reseat 24-pin ATX power connector.\n3. Test PSU with a paperclip or multimeter.",
        "certainty": 0.95,
    },
    {
        "id": "R2", "name": "RAM Seating Fault",
        "conditions": ["power_led_on", "display_black", "beeping_sound"],
        "conclusion": "Memory Module (RAM) Seating or Contact Oxide Error",
        "severity": "Medium",
        "recommendation": "1. Turn off power and remove RAM sticks.\n2. Clean gold contacts with an eraser.\n3. Reseat firmly until side clips click.",
        "certainty": 0.90,
    },
    {
        "id": "R3", "name": "Display Cable / GPU Fault",
        "conditions": ["power_led_on", "display_black", "no_beeping"],
        "conclusion": "Display Cable Fault or GPU Output Disconnected",
        "severity": "Low",
        "recommendation": "1. Check HDMI / DisplayPort cable connection.\n2. Ensure monitor source is set correctly.\n3. Test with integrated motherboard video port.",
        "certainty": 0.85,
    },
    {
        "id": "R4", "name": "DHCP Server Unreachable",
        "conditions": ["wifi_connected", "ip_169_254"],
        "conclusion": "DHCP Leased Address Failure (APIPA Fallback)",
        "severity": "Medium",
        "recommendation": "1. Restart Wi-Fi router / DHCP service.\n2. Run 'ipconfig /renew' in administrator terminal.\n3. Configure temporary static IP address.",
        "certainty": 0.92,
    },
    {
        "id": "R5", "name": "DNS Resolution Failure",
        "conditions": ["can_ping_8888", "browser_cant_resolve"],
        "conclusion": "Domain Name System (DNS) Resolver Misconfiguration",
        "severity": "Low",
        "recommendation": "1. Flush DNS cache via 'ipconfig /flushdns'.\n2. Change DNS settings to Google (8.8.8.8) or Cloudflare (1.1.1.1).\n3. Check browser proxy settings.",
        "certainty": 0.98,
    },
    {
        "id": "R6", "name": "Thermal Throttling & Heat Sink Block",
        "conditions": ["fan_loud", "cpu_throttling"],
        "conclusion": "Thermal Dissipation Failure (Dried Thermal Paste / Dust Block)",
        "severity": "High",
        "recommendation": "1. Clean heatsink fins of accumulated dust.\n2. Remove old thermal compound with isopropyl alcohol.\n3. Apply fresh high-conductivity thermal paste.",
        "certainty": 0.88,
    },
    {
        "id": "R7", "name": "Mechanical Hard Disk Failure",
        "conditions": ["clicking_noise", "os_boot_loop"],
        "conclusion": "Storage HDD Head Crash or Mechanical Read Failure",
        "severity": "Critical",
        "recommendation": "1. Discontinue read operations immediately to prevent platter damage.\n2. Boot from live USB to attempt data recovery.\n3. Replace storage drive with a modern NVMe SSD.",
        "certainty": 0.96,
    },
    {
        "id": "R8", "name": "ISP WAN Fiber / Cable Outage",
        "conditions": ["router_lights_red"],
        "conclusion": "External Internet Service Provider (ISP) Line Outage",
        "severity": "Medium",
        "recommendation": "1. Inspect optical fiber patch cord for bends.\n2. Power cycle the optical terminal / modem.\n3. Contact ISP technical support to report local outage.",
        "certainty": 0.94,
    },
]


def run_inference_engine(active_symptoms):
    active_set = set(active_symptoms or [])
    fired_rules, unfired_rules = [], []
    for rule in RULES_DATABASE:
        conds = rule["conditions"]
        satisfied = all(c in active_set for c in conds)
        match_count = sum(1 for c in conds if c in active_set)
        record = {
            "id": rule["id"],
            "name": rule["name"],
            "conditions": [SYMPTOMS_CATALOG.get(c, c) for c in conds],
            "conclusion": rule["conclusion"],
            "severity": rule["severity"],
            "recommendation": rule["recommendation"],
            "certainty": rule["certainty"],
            "match_ratio": f"{match_count}/{len(conds)}",
        }
        (fired_rules if satisfied else unfired_rules).append(record)
    return {
        "app": "helpdesk",
        "active_symptoms": [SYMPTOMS_CATALOG.get(s, s) for s in (active_symptoms or [])],
        "active_symptom_keys": active_symptoms or [],
        "rules_evaluated": len(RULES_DATABASE),
        "rules_fired_count": len(fired_rules),
        "fired_rules": fired_rules,
        "unfired_rules": unfired_rules,
        "status": "Diagnosis derived successfully" if fired_rules else "No matching diagnosis found (insufficient symptoms)",
    }


# =============================================================================
# 1) AI SMART LOAN ELIGIBILITY ADVISOR
# =============================================================================

def analyze_loan(data):
    income = float(data.get("income", 65000))
    credit = float(data.get("credit_score", 760))
    employment = (data.get("employment") or "Permanent").strip()
    existing_loan = (data.get("existing_loan") or "No").strip().lower() in ("yes", "true", "1")
    experience = float(data.get("experience", 5))
    loan_amount = float(data.get("loan_amount", 800000))
    repayment = (data.get("repayment_history") or "Good").strip()

    score = 40.0
    factors_pos, factors_neg, fired = [], [], []

    # Rules (explainable expert system style)
    if credit >= 750:
        score += 22
        factors_pos.append("Good credit score")
        fired.append({"id": "L1", "rule": "IF credit_score >= 750 THEN boost eligibility", "effect": "+22"})
    elif credit >= 650:
        score += 10
        factors_pos.append("Acceptable credit score")
        fired.append({"id": "L1b", "rule": "IF credit_score >= 650 THEN moderate boost", "effect": "+10"})
    else:
        score -= 20
        factors_neg.append("Low credit score")
        fired.append({"id": "L1c", "rule": "IF credit_score < 650 THEN reduce eligibility", "effect": "-20"})

    if employment.lower() in ("permanent", "salaried", "government"):
        score += 15
        factors_pos.append("Stable employment")
        fired.append({"id": "L2", "rule": "IF employment is Permanent/Salaried THEN boost", "effect": "+15"})
    elif employment.lower() in ("self-employed", "contract"):
        score += 5
        factors_pos.append("Self-employed / contract income considered")
        fired.append({"id": "L2b", "rule": "IF employment is Contract/Self THEN small boost", "effect": "+5"})
    else:
        score -= 10
        factors_neg.append("Unstable employment type")
        fired.append({"id": "L2c", "rule": "IF employment is Temporary/Other THEN reduce", "effect": "-10"})

    if not existing_loan:
        score += 10
        factors_pos.append("No existing loan")
        fired.append({"id": "L3", "rule": "IF no existing loan THEN boost", "effect": "+10"})
    else:
        score -= 8
        factors_neg.append("Existing loan increases risk")
        fired.append({"id": "L3b", "rule": "IF existing loan THEN reduce", "effect": "-8"})

    # Income vs EMI proxy (assume 12% annual, 5 years ~ rough EMI factor)
    monthly_emi_proxy = loan_amount / 60.0
    income_ratio = monthly_emi_proxy / max(income, 1)
    if income_ratio <= 0.35:
        score += 15
        factors_pos.append("Sufficient income for requested loan")
        fired.append({"id": "L4", "rule": "IF EMI/income <= 35% THEN boost", "effect": "+15"})
    elif income_ratio <= 0.50:
        score += 5
        factors_pos.append("Borderline income capacity")
        fired.append({"id": "L4b", "rule": "IF EMI/income <= 50% THEN small boost", "effect": "+5"})
    else:
        score -= 18
        factors_neg.append("Requested loan high relative to income")
        fired.append({"id": "L4c", "rule": "IF EMI/income > 50% THEN reduce", "effect": "-18"})

    if experience >= 3:
        score += 8
        factors_pos.append(f"Adequate work experience ({experience:g} years)")
        fired.append({"id": "L5", "rule": "IF experience >= 3 years THEN boost", "effect": "+8"})
    else:
        score -= 6
        factors_neg.append("Limited work experience")
        fired.append({"id": "L5b", "rule": "IF experience < 3 years THEN reduce", "effect": "-6"})

    if repayment.lower() in ("good", "excellent"):
        score += 8
        factors_pos.append("Positive repayment history")
        fired.append({"id": "L6", "rule": "IF repayment history Good/Excellent THEN boost", "effect": "+8"})
    elif repayment.lower() in ("average",):
        score += 0
    else:
        score -= 15
        factors_neg.append("Poor previous repayment history")
        fired.append({"id": "L6b", "rule": "IF repayment history Poor THEN reduce", "effect": "-15"})

    score = max(5.0, min(97.0, score))
    eligible_pct = round(score, 1)
    not_eligible_pct = round(100 - eligible_pct, 1)

    if eligible_pct >= 75:
        level = "HIGH"
    elif eligible_pct >= 50:
        level = "MEDIUM"
    else:
        level = "LOW"

    explanation = (
        "The applicant satisfies most of the selected eligibility criteria."
        if level == "HIGH"
        else "Some criteria are borderline; human review is recommended."
        if level == "MEDIUM"
        else "Multiple risk factors reduce eligibility under current rules."
    )

    return {
        "app": "loan",
        "title": "AI Loan Eligibility Advisor",
        "inputs": {
            "monthly_income": income,
            "credit_score": credit,
            "existing_loan": "Yes" if existing_loan else "No",
            "employment": employment,
            "experience_years": experience,
            "requested_loan": loan_amount,
            "repayment_history": repayment,
        },
        "eligibility": level,
        "probability": {"eligible": eligible_pct, "not_eligible": not_eligible_pct},
        "important_factors": factors_pos,
        "risk_factors": factors_neg,
        "fired_rules": fired,
        "rules_fired_count": len(fired),
        "explanation": explanation,
        "ethics_note": (
            "This is an educational AI prediction, not an actual lending decision. "
            "Discuss fairness, bias, explainability, privacy, and human oversight."
        ),
        "status": f"Eligibility assessed as {level}",
    }


# =============================================================================
# 2) AI TRAFFIC SIGNAL DECISION SYSTEM
# =============================================================================

def analyze_traffic(data):
    lane_a = int(data.get("lane_a", 45))
    lane_b = int(data.get("lane_b", 12))
    lane_c = int(data.get("lane_c", 8))
    emergency = (data.get("emergency") or "No").strip().lower() in ("yes", "true", "1")
    emergency_lane = (data.get("emergency_lane") or "A").strip().upper()
    if emergency_lane not in ("A", "B", "C"):
        emergency_lane = "A"

    densities = {"A": lane_a, "B": lane_b, "C": lane_c}
    fired = []

    if emergency:
        green = emergency_lane
        reason = f"Emergency vehicle detected on Lane {emergency_lane} -- priority override."
        fired.append({
            "id": "T1",
            "rule": "IF emergency_vehicle THEN give GREEN to emergency lane",
            "effect": f"Lane {green} = GREEN (priority)",
        })
    else:
        green = max(densities, key=densities.get)
        reason = f"Highest traffic density on Lane {green} ({densities[green]} vehicles)."
        fired.append({
            "id": "T2",
            "rule": "IF no emergency THEN GREEN = argmax(lane density)",
            "effect": f"Lane {green} = GREEN",
        })

    # Secondary: if another lane is nearly empty, keep it red (already default)
    for lane, count in densities.items():
        if lane != green and count >= 40 and not emergency:
            fired.append({
                "id": f"T3-{lane}",
                "rule": f"IF Lane {lane} density high but not max THEN schedule next cycle",
                "effect": f"Lane {lane} remains RED this cycle",
            })

    signals = {
        "A": "GREEN" if green == "A" else "RED",
        "B": "GREEN" if green == "B" else "RED",
        "C": "GREEN" if green == "C" else "RED",
    }

    return {
        "app": "traffic",
        "title": "AI Traffic Signal Decision System",
        "inputs": {
            "lane_a": lane_a,
            "lane_b": lane_b,
            "lane_c": lane_c,
            "emergency_vehicle": "Yes" if emergency else "No",
            "emergency_lane": emergency_lane if emergency else None,
        },
        "signals": signals,
        "green_lane": green,
        "reason": reason,
        "fired_rules": fired,
        "rules_fired_count": len(fired),
        "dashboard": [
            {"lane": "A", "vehicles": lane_a, "signal": signals["A"]},
            {"lane": "B", "vehicles": lane_b, "signal": signals["B"]},
            {"lane": "C", "vehicles": lane_c, "signal": signals["C"]},
        ],
        "explanation": reason,
        "status": f"Lane {green} granted GREEN",
    }


# =============================================================================
# 3) AI MACHINE MAINTENANCE DECISION SYSTEM
# =============================================================================

def analyze_maintenance(data):
    temp = float(data.get("temperature", 82))
    vibration = (data.get("vibration") or "High").strip()
    pressure = (data.get("pressure") or "Normal").strip()
    cycle_time = float(data.get("cycle_time", 14))
    production = (data.get("production") or "Below Target").strip()

    risk = 20
    factors, fired = [], []
    area = "General Inspection"

    if temp >= 80:
        risk += 25
        factors.append("Elevated temperature")
        fired.append({"id": "M1", "rule": "IF temperature >= 80C THEN raise risk", "effect": "+25"})
        area = "Thermal / Cooling System"
    elif temp >= 70:
        risk += 10
        factors.append("Warm operating temperature")
        fired.append({"id": "M1b", "rule": "IF temperature >= 70C THEN mild risk", "effect": "+10"})

    if vibration.lower() == "high":
        risk += 30
        factors.append("High vibration")
        fired.append({"id": "M2", "rule": "IF vibration = High THEN raise risk (bearing/mech)", "effect": "+30"})
        area = "Mechanical Maintenance"
    elif vibration.lower() == "medium":
        risk += 12
        factors.append("Moderate vibration")
        fired.append({"id": "M2b", "rule": "IF vibration = Medium THEN mild risk", "effect": "+12"})

    if pressure.lower() in ("high", "low"):
        risk += 15
        factors.append(f"Abnormal pressure ({pressure})")
        fired.append({"id": "M3", "rule": "IF pressure abnormal THEN raise risk", "effect": "+15"})
        if area == "General Inspection":
            area = "Hydraulic / Pneumatic System"

    if cycle_time >= 12:
        risk += 10
        factors.append("Extended cycle time")
        fired.append({"id": "M4", "rule": "IF cycle_time high THEN raise risk", "effect": "+10"})

    if production.lower() in ("below target", "low", "reduced"):
        risk += 12
        factors.append("Production reduction")
        fired.append({"id": "M5", "rule": "IF production below target THEN raise risk", "effect": "+12"})

    risk = max(5, min(98, risk))
    if risk >= 70:
        status = "ATTENTION REQUIRED"
        level = "HIGH"
        action = "Inspect bearing/vibration system and cooling assembly immediately. Schedule maintenance stop."
    elif risk >= 40:
        status = "MONITOR CLOSELY"
        level = "MEDIUM"
        action = "Increase sensor polling; plan preventive maintenance within the next shift."
    else:
        status = "NORMAL"
        level = "LOW"
        action = "Continue production. Routine check at next scheduled maintenance."

    return {
        "app": "maintenance",
        "title": "AI Machine Maintenance Decision System",
        "inputs": {
            "temperature_c": temp,
            "vibration": vibration,
            "pressure": pressure,
            "cycle_time_sec": cycle_time,
            "production": production,
        },
        "machine_status": status,
        "risk_level": level,
        "risk_score": risk,
        "possible_area": area,
        "recommended_action": action,
        "reasons": factors,
        "fired_rules": fired,
        "rules_fired_count": len(fired),
        "gauges": {
            "temperature": temp,
            "temperature_max": 120,
            "vibration_level": {"low": 25, "medium": 55, "high": 85}.get(vibration.lower(), 55),
            "risk": risk,
        },
        "explanation": f"Risk assessed as {level} based on sensor rules for Industry 4.0 predictive maintenance.",
        "status": status,
    }


# =============================================================================
# UNIFIED DISPATCHER
# =============================================================================

def decision_arena(payload):
    app_name = (payload.get("app") or payload.get("mode") or "loan").lower()
    if app_name in ("loan", "loan_advisor", "eligibility"):
        return analyze_loan(payload)
    if app_name in ("traffic", "signal", "traffic_signal"):
        return analyze_traffic(payload)
    if app_name in ("maintenance", "machine", "industry"):
        return analyze_maintenance(payload)
    if app_name in ("helpdesk", "it", "expert"):
        return run_inference_engine(payload.get("symptoms", []))
    # Default: if symptoms present, legacy path
    if payload.get("symptoms") is not None:
        return run_inference_engine(payload.get("symptoms", []))
    return analyze_loan(payload)
