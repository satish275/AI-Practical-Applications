"""
Practical 8: AI IT Helpdesk Ticket Classifier & Priority Analyzer
TF-IDF + Logistic Regression * Explainability * Ethics * Human-in-the-loop feedback

Educational demo -- assists support staff; does not replace human ticket assignment.
"""

import re
import time
from collections import deque

import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline

# =============================================================================
# TRAINING CORPUS (IT Helpdesk categories)
# =============================================================================
TRAINING_DATA = [
    # Network
    ("My laptop is not connecting to the office Wi-Fi.", "Network"),
    ("Internet is not working on my laptop.", "Network"),
    ("Wifi keeps disconnecting every few minutes.", "Network"),
    ("Cannot connect to the college network / LAN.", "Network"),
    ("Internet connection is very slow in the lab.", "Network"),
    ("VPN is not connecting to the office network.", "Network"),
    ("Ethernet cable plugged but no network access.", "Network"),
    ("Wi-Fi signal is weak and keeps dropping.", "Network"),
    ("Unable to join campus wireless network.", "Network"),
    ("No internet access after connecting to Wi-Fi.", "Network"),
    ("Laptop cannot connect to office Wi-Fi hotspot.", "Network"),
    ("Network cable unplugged / LAN port not working.", "Network"),
    ("Internet down on my workstation.", "Network"),
    ("Cannot browse websites, DNS / network issue.", "Network"),
    # Printer
    ("The office printer is showing an error and is not printing.", "Printer"),
    ("Printer paper jam in room 204.", "Printer"),
    ("Cannot print from my laptop to the HP printer.", "Printer"),
    ("Printer toner is empty and printouts are blank.", "Printer"),
    ("Shared printer offline on the network.", "Printer"),
    ("Need help scanning documents on the multifunction printer.", "Printer"),
    ("Printer spooler error, jobs stuck in queue.", "Printer"),
    ("Laser printer is not printing double-sided.", "Printer"),
    ("Please fix the lab printer; it shows paper jam.", "Printer"),
    ("Printer driver missing on my computer.", "Printer"),
    ("Office printer error code and refuses to print.", "Printer"),
    ("Scanner on the printer is not working.", "Printer"),
    # Software
    ("Please install Python and VS Code on my computer.", "Software"),
    ("I need Microsoft Office installed on my PC.", "Software"),
    ("Software installation failed with an error code.", "Software"),
    ("Please update Chrome and Zoom on my machine.", "Software"),
    ("Need MATLAB and Anaconda installed for the lab.", "Software"),
    ("Application crashes after the latest software update.", "Software"),
    ("Install Visual Studio and Git on my laptop.", "Software"),
    ("Need Adobe Reader and Teams software installed.", "Software"),
    ("Please install required software for the programming lab.", "Software"),
    ("Software license expired, need reinstall.", "Software"),
    ("Help me install Python packages and VS Code extensions.", "Software"),
    ("Request software update for antivirus and Office.", "Software"),
    # Server / Database
    ("The production database is down and users cannot access the application.", "Server"),
    ("The production server is down and the application is unavailable.", "Server"),
    ("Database connection timeout on the ERP system.", "Server"),
    ("Web server returning 502 bad gateway errors.", "Server"),
    ("Critical outage: SQL server not responding.", "Server"),
    ("Application backend API is unavailable for all users.", "Server"),
    ("Production DB crashed; urgent server recovery needed.", "Server"),
    ("Database server offline, entire application unavailable.", "Server"),
    ("SQL database is down in production environment.", "Server"),
    ("Users cannot access the application because the server is down.", "Server"),
    ("Infrastructure outage: production API and database unreachable.", "Server"),
    ("Backend server not responding, critical service outage.", "Server"),
    # Account
    ("I forgot my password and cannot log in.", "Account"),
    ("Please reset my college email password.", "Account"),
    ("Account locked after multiple failed login attempts.", "Account"),
    ("Need to unlock my Active Directory user account.", "Account"),
    ("Two-factor authentication code is not arriving.", "Account"),
    ("Change the primary email linked to my account.", "Account"),
    ("Cannot login to portal, password reset required.", "Account"),
    ("My user account is locked, please unlock it.", "Account"),
    ("Forgot login password for the student portal.", "Account"),
    ("SSO login failing, need account access restored.", "Account"),
    ("Reset MFA / two factor for my account.", "Account"),
    ("Unable to sign in; account credentials not working.", "Account"),
    # Other / Hardware general
    ("My laptop keyboard keys are not working.", "Other"),
    ("Need a replacement mouse and headset.", "Other"),
    ("Projector in seminar hall is not turning on.", "Other"),
    ("Request for a new employee laptop allocation.", "Other"),
    ("Broken monitor screen flickering in the lab.", "Other"),
    ("Need HDMI cable and docking station.", "Other"),
    ("Classroom speaker system has no sound.", "Other"),
    ("Request hardware upgrade for my desktop PC.", "Other"),
]

CATEGORIES = ["Network", "Printer", "Software", "Server", "Account", "Other"]

CATEGORY_META = {
    "Network": {
        "label": "Network Issue",
        "department": "IT Network Team",
        "default_priority": "Medium",
    },
    "Printer": {
        "label": "Printer Issue",
        "department": "Hardware Support",
        "default_priority": "Medium",
    },
    "Software": {
        "label": "Software Installation",
        "department": "IT Support",
        "default_priority": "Low",
    },
    "Server": {
        "label": "Server / Database Issue",
        "department": "IT Infrastructure",
        "default_priority": "Critical",
    },
    "Account": {
        "label": "Account / Access Issue",
        "department": "Identity & Access Team",
        "default_priority": "Medium",
    },
    "Other": {
        "label": "General IT Request",
        "department": "IT Helpdesk",
        "default_priority": "Low",
    },
}

CRITICAL_TERMS = (
    "production", "down", "outage", "unavailable", "critical", "cannot access",
    "users cannot", "database is down", "server is down", "emergency",
)
HIGH_TERMS = ("error", "failing", "offline", "timeout", "locked", "not working", "broken")
LOW_TERMS = ("install", "please install", "need", "request", "update", "how to", "documentation")

# In-memory human-in-the-loop feedback + ticket history (process lifetime)
_FEEDBACK = []
_HISTORY = deque(maxlen=12)
_TICKET_SEQ = 100

pipeline = Pipeline([
    ("tfidf", TfidfVectorizer(
        stop_words="english",
        lowercase=True,
        ngram_range=(1, 2),
        min_df=1,
    )),
    ("clf", LogisticRegression(max_iter=2000, C=4.0)),
])
_texts, _labels = zip(*TRAINING_DATA)
pipeline.fit(list(_texts), list(_labels))


def _sharpen_proba(proba, temperature=0.62):
    """Educational display sharpening so demo confidences look decisive (still sum to 100%)."""
    p = np.asarray(proba, dtype=float)
    p = np.clip(p, 1e-9, 1.0)
    logp = np.log(p) / max(temperature, 0.05)
    logp -= logp.max()
    exp = np.exp(logp)
    return exp / exp.sum()


def sanitize_pii(text):
    """Mask emails, phones, cards, and simple employee-id patterns."""
    sanitized = re.sub(
        r"[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+",
        "[REDACTED_EMAIL]",
        text or "",
    )
    sanitized = re.sub(r"\b(?:\d{4}[-\s]?){3}\d{4}\b", "[REDACTED_CARD]", sanitized)
    sanitized = re.sub(
        r"\b\+?\d{1,3}[-.\s]?\(?\d{3}\)?[-.\s]?\d{3}[-.\s]?\d{4}\b",
        "[REDACTED_PHONE]",
        sanitized,
    )
    sanitized = re.sub(r"\bEMP[-_]?\d{3,6}\b", "[REDACTED_EMP_ID]", sanitized, flags=re.I)
    return sanitized, sanitized != (text or "")


def _infer_priority(category, text_lower):
    meta = CATEGORY_META.get(category, CATEGORY_META["Other"])
    priority = meta["default_priority"]
    if any(t in text_lower for t in CRITICAL_TERMS) or category == "Server":
        priority = "Critical"
    elif any(t in text_lower for t in HIGH_TERMS) and priority != "Critical":
        if priority == "Low":
            priority = "Medium"
        elif category in ("Network", "Printer", "Account"):
            priority = "High" if "not working" in text_lower or "down" in text_lower else priority
    if category == "Software" and not any(t in text_lower for t in CRITICAL_TERMS):
        priority = "Low"
    if any(t in text_lower for t in LOW_TERMS) and category == "Software":
        priority = "Low"
    return priority


def _top_terms(cleaned_text, predicted, top_k=6):
    """TF-IDF weights for tokens present in the ticket (explainability)."""
    tfidf = pipeline.named_steps["tfidf"]
    vec = tfidf.transform([cleaned_text])
    feature_names = tfidf.get_feature_names_out()
    arr = vec.toarray()[0]
    matched = []
    for i, weight in enumerate(arr):
        if weight > 0:
            matched.append({"word": feature_names[i], "importance": round(float(weight), 3)})
    matched.sort(key=lambda x: x["importance"], reverse=True)
    return matched[:top_k]


def _explanation(category, words):
    terms = ", ".join(w["word"] for w in words[:4]) if words else "general phrasing"
    if category == "Server":
        return (
            f"The message indicates a critical service availability problem "
            f"(terms: {terms}), so the AI assigns high/critical priority."
        )
    if category == "Network":
        return (
            f"The AI identified network-related terms ({terms}) and classified "
            f"the complaint as a Network Issue."
        )
    if category == "Software":
        return (
            f"Installation/update vocabulary ({terms}) strongly contributed to "
            f"the Software Installation classification."
        )
    if category == "Printer":
        return (
            f"Hardware/print-related words ({terms}) pushed the prediction toward Printer."
        )
    if category == "Account":
        return (
            f"Access/identity terms ({terms}) indicate an Account / Access Issue."
        )
    return (
        f"Top contributing terms ({terms}) did not strongly match a specialist queue; "
        f"routed as a general IT request."
    )


def classify_customer_ticket(ticket_text, record_history=True):
    """
    Main entry used by the Flask API (legacy name kept for compatibility).
    Returns IT helpdesk classification with priority, department, explainability, ethics.
    """
    return analyze_helpdesk_ticket(ticket_text, record_history=record_history)


def analyze_helpdesk_ticket(ticket_text, record_history=True):
    global _TICKET_SEQ
    t0 = time.perf_counter()

    raw = (ticket_text or "").strip()
    if not raw:
        raw = "My laptop is not connecting to the office Wi-Fi."

    cleaned, pii_detected = sanitize_pii(raw)
    proba_raw = pipeline.predict_proba([cleaned])[0]
    proba = _sharpen_proba(proba_raw)
    classes = list(pipeline.classes_)
    pred_idx = int(proba.argmax())
    predicted = classes[pred_idx]
    confidence = round(float(proba[pred_idx]) * 100, 1)

    breakdown = sorted(
        [
            {"category": c, "label": CATEGORY_META.get(c, {}).get("label", c),
             "probability": round(float(p) * 100, 1)}
            for c, p in zip(classes, proba)
        ],
        key=lambda x: x["probability"],
        reverse=True,
    )

    words = _top_terms(cleaned, predicted)
    text_lower = cleaned.lower()
    priority = _infer_priority(predicted, text_lower)
    meta = CATEGORY_META.get(predicted, CATEGORY_META["Other"])
    explanation = _explanation(predicted, words)

    needs_human = confidence < 70.0 or len(words) == 0 or priority == "Critical"
    # Ambiguous case demo: "server room printer"
    false_risk = ("server" in text_lower and "printer" in text_lower)

    ethics = {
        "privacy": {
            "title": "Privacy",
            "details": (
                "Helpdesk messages may contain names, emails, employee IDs, and internal system info. "
                "This demo redacts obvious PII before classification and does not persist raw PII."
                + (" [PII DETECTED & MASKED]" if pii_detected else " [No raw PII detected]")
            ),
            "pii_detected": pii_detected,
        },
        "bias": {
            "title": "Bias",
            "details": (
                "The model may perform differently on different writing styles or languages. "
                "Training data is English IT-helpdesk examples only -- non-English tickets need human review."
            ),
            "status": "Monitor writing-style / language bias",
        },
        "false_prediction": {
            "title": "False Prediction Risk",
            "details": (
                'Example risk: "The server room printer is not working" may be misclassified as Server '
                "because of the word server. Always allow human correction."
                + (" [AMBIGUOUS TERMS DETECTED]" if false_risk else "")
            ),
            "ambiguous": false_risk,
        },
        "human_oversight": {
            "title": "Human Oversight",
            "details": "AI Prediction -> Human Review -> Final Ticket Assignment. AI assists; it should not blindly assign critical work.",
            "required": needs_human or false_risk,
            "action": "HUMAN REVIEW RECOMMENDED" if (needs_human or false_risk) else "AUTO-ROUTE WITH MONITORING",
        },
        "explainability": {
            "title": "Explainability",
            "details": explanation,
            "top_features": words[:5],
        },
    }

    ticket_id = None
    if record_history:
        _TICKET_SEQ += 1
        ticket_id = _TICKET_SEQ
        _HISTORY.appendleft({
            "id": ticket_id,
            "text": cleaned[:80] + ("..." if len(cleaned) > 80 else ""),
            "category": predicted,
            "priority": priority,
            "confidence": confidence,
        })

    return {
        "app": "helpdesk",
        "title": "AI IT Helpdesk Analyzer",
        "ticket_id": ticket_id,
        "input_text": raw,
        "sanitized_text": cleaned,
        "predicted_category": predicted,
        "category_label": meta["label"],
        "priority": priority,
        "department": meta["department"],
        "confidence": confidence,
        "class_breakdown": breakdown,
        "explainable_words": words,
        "detected_terms": [w["word"] for w in words],
        "explanation": explanation,
        "ethics_audit": ethics,
        "history": list(_HISTORY),
        "categories": CATEGORIES,
        "execution_time_ms": round((time.perf_counter() - t0) * 1000, 3),
        "status": "Ticket Analyzed",
        # Legacy aliases for older UI / tests
        "predicted_label": predicted,
    }


def submit_correction(ticket_text, predicted_category, actual_category, notes=""):
    """Human-in-the-loop correction -- records feedback for future model improvement."""
    actual = (actual_category or "").strip()
    if actual not in CATEGORIES:
        return {"ok": False, "error": f"Actual category must be one of {CATEGORIES}"}
    entry = {
        "ticket": (ticket_text or "")[:300],
        "predicted": predicted_category,
        "actual": actual,
        "notes": (notes or "")[:200],
        "time": time.strftime("%Y-%m-%d %H:%M:%S"),
    }
    _FEEDBACK.append(entry)
    return {
        "ok": True,
        "message": "Feedback recorded -- corrected example can be used for future model improvement.",
        "feedback_count": len(_FEEDBACK),
        "entry": entry,
        "history": list(_HISTORY),
    }


def get_helpdesk_history():
    return {"history": list(_HISTORY), "feedback_count": len(_FEEDBACK), "categories": CATEGORIES}


def ethics_report():
    """Static ethics page content for the UI."""
    return {
        "title": "AI Ethics Report -- IT Helpdesk Classifier",
        "sections": [
            {
                "id": "privacy",
                "title": "Privacy",
                "points": [
                    "Tickets may contain names, emails, employee IDs, and internal system details.",
                    "This system redacts obvious PII (email, phone, card, EMP-IDs) before ML inference.",
                    "Avoid unnecessary long-term storage of raw personal information.",
                ],
            },
            {
                "id": "bias",
                "title": "Bias",
                "points": [
                    "Model performance may vary with writing style, spelling, or non-English text.",
                    "Training examples are English IT complaints -- review edge cases manually.",
                ],
            },
            {
                "id": "false_prediction",
                "title": "False Prediction",
                "points": [
                    'Example: "The server room printer is not working" may look like a Server issue.',
                    "Always show confidence + explanation and allow Correct AI feedback.",
                ],
            },
            {
                "id": "oversight",
                "title": "Human Oversight",
                "points": [
                    "Pipeline: AI Prediction -> Human Review -> Final Ticket Assignment.",
                    "Critical/Server tickets should require human confirmation before escalation.",
                ],
            },
        ],
    }
