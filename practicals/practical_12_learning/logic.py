"""
Practical 12: AI Learning Model Comparison Using a Student Performance Dataset
================================================================================
Syllabus: Implement a simple AI learning model such as k-NN, Decision Tree,
          Naive Bayes, or Perceptron and compare results on a toy dataset.

Core Operations:
  1. Load or upload dataset (UCI Student Performance, UCI Iris, or custom CSV)
  2. Data preparation (handling missing values, encoding, feature scaling)
  3. Train-test split (configurable test size e.g. 20%, random seed)
  4. Algorithm training & evaluation (k-NN, Decision Tree, Gaussian Naive Bayes, Perceptron)
  5. Metrics computation (Accuracy, Precision, Recall, F1-Score, Confusion Matrix, Latency)
  6. Interactive single-student prediction across all trained algorithms
  7. Export report & tree rule visualization
"""

import os
import io
import time
import numpy as np
import pandas as pd
from pathlib import Path
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler, LabelEncoder
from sklearn.neighbors import KNeighborsClassifier
from sklearn.tree import DecisionTreeClassifier, export_text
from sklearn.naive_bayes import GaussianNB
from sklearn.linear_model import Perceptron
from sklearn.metrics import (
    accuracy_score, precision_score, recall_score, f1_score, confusion_matrix
)

BASE_DIR = Path(__file__).resolve().parents[2]
STUDENT_CSV = BASE_DIR / "sample_data" / "student_performance_uci.csv"
IRIS_CSV = BASE_DIR / "sample_data" / "iris_dataset.csv"

# Global cache for the last trained models & scaler to power real-time single-sample predictions
TRAINED_SESSION = {
    "dataset_name": "student",
    "feature_cols": ["studytime", "failures", "absences", "Medu", "Fedu", "freetime", "goout", "health", "age"],
    "target_col": "pass_fail",
    "class_names": ["Fail", "Pass"],
    "models": {},
    "scaler": None,
    "encoders": {},
    "benchmarks": []
}


def get_dataset_info(dataset_name="student", custom_csv_text=None):
    """Loads dataset and returns metadata, columns, preview records, and class distribution."""
    if custom_csv_text:
        df = pd.read_csv(io.StringIO(custom_csv_text))
    elif dataset_name == "iris":
        if os.path.exists(IRIS_CSV):
            df = pd.read_csv(IRIS_CSV)
        else:
            from sklearn.datasets import load_iris
            iris = load_iris(as_frame=True)
            df = iris.frame.rename(columns={
                'sepal length (cm)': 'sepal_length',
                'sepal width (cm)': 'sepal_width',
                'petal length (cm)': 'petal_length',
                'petal width (cm)': 'petal_width',
                'target': 'species'
            })
            species_map = {0: 'Setosa', 1: 'Versicolor', 2: 'Virginica'}
            df['species'] = df['species'].map(species_map)
    else:  # "student"
        if os.path.exists(STUDENT_CSV):
            df = pd.read_csv(STUDENT_CSV)
        else:
            df = generate_student_dataset()

    columns = list(df.columns)
    num_cols = list(df.select_dtypes(include=[np.number]).columns)
    cat_cols = list(df.select_dtypes(exclude=[np.number]).columns)

    # Candidate default target
    if "pass_fail" in df.columns:
        default_target = "pass_fail"
    elif "species" in df.columns:
        default_target = "species"
    elif "target" in df.columns:
        default_target = "target"
    else:
        default_target = columns[-1]

    class_counts = df[default_target].value_counts().to_dict()
    preview = df.head(8).to_dict(orient="records")

    return {
        "dataset_name": dataset_name,
        "total_rows": len(df),
        "total_columns": len(columns),
        "columns": columns,
        "numerical_columns": num_cols,
        "categorical_columns": cat_cols,
        "default_target": default_target,
        "class_distribution": class_counts,
        "preview_records": preview
    }


def train_and_compare_models(
    dataset_name="student",
    custom_csv_text=None,
    selected_features=None,
    target_col=None,
    test_size=0.20,
    random_state=42,
    algorithms=None,
    knn_k=5,
    tree_depth=4,
    perceptron_iter=1000
):
    """
    Core benchmark function:
    1. Loads dataset
    2. Encodes and scales features
    3. Executes train/test split on identical data
    4. Trains selected classifiers (k-NN, Decision Tree, Naive Bayes, Perceptron)
    5. Computes Accuracy, Precision, Recall, F1, Confusion Matrix, and Execution Latencies
    6. Stores trained artifacts in TRAINED_SESSION for instant single-student inference
    """
    global TRAINED_SESSION

    # 1. Load Data
    if custom_csv_text:
        df = pd.read_csv(io.StringIO(custom_csv_text))
    elif dataset_name == "iris":
        df = pd.read_csv(IRIS_CSV) if os.path.exists(IRIS_CSV) else pd.read_csv(io.StringIO(""))
    else:
        if os.path.exists(STUDENT_CSV):
            df = pd.read_csv(STUDENT_CSV)
        else:
            df = generate_student_dataset()

    # Determine Target
    if not target_col or target_col not in df.columns:
        if "pass_fail" in df.columns:
            target_col = "pass_fail"
        elif "species" in df.columns:
            target_col = "species"
        elif "target" in df.columns:
            target_col = "target"
        else:
            target_col = df.columns[-1]

    # Determine Features
    if not selected_features:
        if dataset_name == "student" and "studytime" in df.columns:
            default_candidates = ["studytime", "failures", "absences", "Medu", "Fedu", "freetime", "goout", "health", "age"]
            selected_features = [c for c in default_candidates if c in df.columns]
        elif dataset_name == "iris":
            selected_features = [c for c in ["sepal_length", "sepal_width", "petal_length", "petal_width"] if c in df.columns]
        else:
            selected_features = [c for c in df.columns if c != target_col]

    # Exclude target from features if accidentally included
    selected_features = [c for c in selected_features if c != target_col and c in df.columns]

    # Don't include G3 if target is pass_fail (to prevent data leakage as requested)
    if target_col == "pass_fail":
        selected_features = [c for c in selected_features if c not in ["G3", "G1", "G2"]]

    # Fallback if no features selected
    if not selected_features:
        selected_features = [c for c in df.columns if c != target_col][:4]

    # 2. Preprocess Data
    sub_df = df[selected_features + [target_col]].dropna()

    encoders = {}
    X_matrix = []
    feature_names = []

    for col in selected_features:
        if sub_df[col].dtype == object or str(sub_df[col].dtype).startswith("category"):
            le = LabelEncoder()
            col_vals = le.fit_transform(sub_df[col].astype(str))
            encoders[col] = le
            X_matrix.append(col_vals)
        else:
            X_matrix.append(sub_df[col].values)
        feature_names.append(col)

    X = np.column_stack(X_matrix)

    # Encode target
    y_raw = sub_df[target_col].values
    target_encoder = LabelEncoder()
    y = target_encoder.fit_transform(y_raw)
    class_labels = [str(c) for c in target_encoder.classes_]

    # 3. Train-Test Split (stratified when possible)
    try:
        X_train, X_test, y_train, y_test = train_test_split(
            X, y, test_size=float(test_size), random_state=int(random_state), stratify=y
        )
    except Exception:
        X_train, X_test, y_train, y_test = train_test_split(
            X, y, test_size=float(test_size), random_state=int(random_state)
        )

    # Scale features for distance/linear models (k-NN, Perceptron)
    scaler = StandardScaler()
    X_train_scaled = scaler.fit_transform(X_train)
    X_test_scaled = scaler.transform(X_test)

    # 4. Model Selection
    if not algorithms:
        algorithms = ["k-NN", "Decision Tree", "Naive Bayes", "Perceptron"]

    models_config = {
        "k-NN": {
            "model": KNeighborsClassifier(n_neighbors=int(knn_k), weights="uniform", metric="euclidean"),
            "scaled": True,
            "params": f"k={knn_k}, metric=Euclidean",
            "desc": "Instance-based non-parametric classifier. Votes on nearest k neighbors in scaled feature space."
        },
        "Decision Tree": {
            "model": DecisionTreeClassifier(max_depth=int(tree_depth) if tree_depth else None, random_state=int(random_state), criterion="gini"),
            "scaled": False,
            "params": f"max_depth={tree_depth or 'None'}, criterion=Gini",
            "desc": "Hierarchical decision rules partitioning feature space to maximize purity/minimize Gini impurity."
        },
        "Naive Bayes": {
            "model": GaussianNB(),
            "scaled": False,
            "params": "Gaussian conditional independence",
            "desc": "Probabilistic classifier applying Bayes' Theorem with strong class-conditional feature independence."
        },
        "Perceptron": {
            "model": Perceptron(max_iter=int(perceptron_iter), tol=1e-3, random_state=int(random_state)),
            "scaled": True,
            "params": f"max_iter={perceptron_iter}, scaled=True",
            "desc": "Fundamental single-layer threshold neuron learning a linear hyperplane decision boundary."
        }
    }

    benchmarks = []
    trained_models = {}
    tree_text_rules = ""

    best_model_name = None
    best_f1 = -1.0

    for name in algorithms:
        if name not in models_config:
            continue
        cfg = models_config[name]
        clf = cfg["model"]
        use_scaled = cfg["scaled"]

        X_tr = X_train_scaled if use_scaled else X_train
        X_te = X_test_scaled if use_scaled else X_test

        # Measure training latency
        t0 = time.perf_counter()
        clf.fit(X_tr, y_train)
        train_time_ms = round((time.perf_counter() - t0) * 1000, 3)

        # Measure prediction latency
        t1 = time.perf_counter()
        y_pred = clf.predict(X_te)
        pred_time_ms = round((time.perf_counter() - t1) * 1000, 3)

        # Metrics
        acc = round(accuracy_score(y_test, y_pred) * 100, 2)
        prec = round(precision_score(y_test, y_pred, average="weighted", zero_division=0) * 100, 2)
        rec = round(recall_score(y_test, y_pred, average="weighted", zero_division=0) * 100, 2)
        f1 = round(f1_score(y_test, y_pred, average="weighted", zero_division=0) * 100, 2)

        # Confusion Matrix
        cm = confusion_matrix(y_test, y_pred).tolist()

        trained_models[name] = {
            "clf": clf,
            "scaled": use_scaled
        }

        if f1 > best_f1:
            best_f1 = f1
            best_model_name = name

        # Export textual rules for Decision Tree
        if name == "Decision Tree":
            try:
                tree_text_rules = export_text(clf, feature_names=feature_names, max_depth=3)
            except Exception:
                tree_text_rules = "Tree export unavailable for current feature set."

        benchmarks.append({
            "model_name": name,
            "parameters": cfg["params"],
            "accuracy": acc,
            "precision": prec,
            "recall": rec,
            "f1_score": f1,
            "train_time_ms": train_time_ms,
            "pred_time_ms": pred_time_ms,
            "confusion_matrix": cm,
            "description": cfg["desc"]
        })

    # Update session cache
    TRAINED_SESSION = {
        "dataset_name": dataset_name,
        "feature_cols": selected_features,
        "target_col": target_col,
        "class_names": class_labels,
        "models": trained_models,
        "scaler": scaler,
        "encoders": encoders,
        "benchmarks": benchmarks,
        "target_encoder": target_encoder
    }

    return {
        "success": True,
        "dataset_name": dataset_name,
        "target_column": target_col,
        "class_labels": class_labels,
        "selected_features": selected_features,
        "train_samples": len(X_train),
        "test_samples": len(X_test),
        "test_split_ratio": test_size,
        "random_state": random_state,
        "best_model_name": best_model_name,
        "best_f1_score": best_f1,
        "model_benchmarks": benchmarks,
        "tree_rules": tree_text_rules,
        "class_counts": {class_labels[i]: int((y == i).sum()) for i in range(len(class_labels))}
    }


def predict_single_record(feature_values: dict):
    """
    Predicts class and probabilities across all trained models for an interactive student record.
    """
    global TRAINED_SESSION

    if not TRAINED_SESSION["models"]:
        # If not trained yet, initialize with default student dataset training
        train_and_compare_models()

    feature_cols = TRAINED_SESSION["feature_cols"]
    scaler = TRAINED_SESSION["scaler"]
    class_names = TRAINED_SESSION["class_names"]

    # Build input row
    row = []
    for col in feature_cols:
        val = feature_values.get(col, 0)
        # Check if categorical
        if col in TRAINED_SESSION["encoders"]:
            le = TRAINED_SESSION["encoders"][col]
            try:
                encoded_val = le.transform([str(val)])[0]
            except Exception:
                encoded_val = 0
            row.append(encoded_val)
        else:
            try:
                row.append(float(val))
            except Exception:
                row.append(0.0)

    sample_raw = np.array([row])
    sample_scaled = scaler.transform(sample_raw)

    predictions = []
    for model_name, item in TRAINED_SESSION["models"].items():
        clf = item["clf"]
        x_in = sample_scaled if item["scaled"] else sample_raw

        pred_idx = int(clf.predict(x_in)[0])
        pred_label = class_names[pred_idx] if pred_idx < len(class_names) else str(pred_idx)

        confidence = None
        proba_dict = {}
        if hasattr(clf, "predict_proba"):
            probs = clf.predict_proba(x_in)[0]
            confidence = round(float(probs[pred_idx]) * 100, 1)
            for i, p in enumerate(probs):
                lbl = class_names[i] if i < len(class_names) else f"Class {i}"
                proba_dict[lbl] = round(float(p) * 100, 1)

        predictions.append({
            "model": model_name,
            "predicted_class": pred_label,
            "predicted_index": pred_idx,
            "confidence": confidence,
            "probabilities": proba_dict
        })

    return {
        "input_features": feature_values,
        "evaluated_features": feature_cols,
        "class_names": class_names,
        "sample_predictions": predictions
    }


# ==============================================================================
# Legacy Compatibility Functions for Test Suite & Older Scripts
# ==============================================================================
def generate_student_dataset():
    """Generates synthetic reproducible dataset matching legacy test signature."""
    np.random.seed(42)
    n_samples = 150
    data = []

    for _ in range(n_samples):
        hours = np.random.uniform(5, 35)
        attendance = np.random.uniform(50, 100)
        assignments = np.random.uniform(40, 100)
        prev_score = np.random.uniform(40, 95)

        composite = (hours * 1.5) + (attendance * 0.3) + (assignments * 0.3) + (prev_score * 0.4)
        if composite >= 105:
            label = 2  # Distinction
        elif composite >= 78:
            label = 1  # Pass
        else:
            label = 0  # At-Risk

        data.append([round(hours, 1), round(attendance, 1), round(assignments, 1), round(prev_score, 1), label])

    df = pd.DataFrame(data, columns=["study_hours", "attendance", "assignments", "prev_score", "target"])
    return df


def evaluate_models():
    """Trains and returns benchmarks matching legacy test signature."""
    df = generate_student_dataset()
    X = df[["study_hours", "attendance", "assignments", "prev_score"]].values
    y = df["target"].values

    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.25, random_state=42, stratify=y)
    scaler = StandardScaler()
    X_train_scaled = scaler.fit_transform(X_train)
    X_test_scaled = scaler.transform(X_test)

    models = {
        "k-NN": (KNeighborsClassifier(n_neighbors=5), True),
        "Decision Tree": (DecisionTreeClassifier(max_depth=4, random_state=42), False),
        "Naive Bayes": (GaussianNB(), False),
        "Perceptron": (Perceptron(max_iter=1000, tol=1e-3, random_state=42), True)
    }

    results = []
    trained_artifacts = {}

    for name, (clf, needs_scaling) in models.items():
        X_tr = X_train_scaled if needs_scaling else X_train
        X_te = X_test_scaled if needs_scaling else X_test

        t0 = time.perf_counter()
        clf.fit(X_tr, y_train)
        train_time_ms = round((time.perf_counter() - t0) * 1000, 3)

        y_pred = clf.predict(X_te)
        acc = round(accuracy_score(y_test, y_pred) * 100, 1)
        prec = round(precision_score(y_test, y_pred, average="weighted", zero_division=0) * 100, 1)
        rec = round(recall_score(y_test, y_pred, average="weighted", zero_division=0) * 100, 1)
        f1 = round(f1_score(y_test, y_pred, average="weighted", zero_division=0) * 100, 1)
        cm = confusion_matrix(y_test, y_pred).tolist()

        trained_artifacts[name] = {"model": clf, "needs_scaling": needs_scaling}

        results.append({
            "model_name": name,
            "accuracy": acc,
            "precision": prec,
            "recall": rec,
            "f1_score": f1,
            "train_time_ms": train_time_ms,
            "confusion_matrix": cm,
            "description": f"{name} supervised classifier."
        })

    return results, scaler, trained_artifacts


def predict_sample(study_hours=20.0, attendance=85.0, assignments=80.0, prev_score=75.0):
    """Legacy endpoint supporting test_app.py."""
    results, scaler, artifacts = evaluate_models()
    sample_raw = np.array([[study_hours, attendance, assignments, prev_score]])
    sample_scaled = scaler.transform(sample_raw)
    class_names = ["At-Risk", "Pass", "Distinction"]

    predictions = []
    for model_name, data in artifacts.items():
        clf = data["model"]
        x_in = sample_scaled if data["needs_scaling"] else sample_raw
        pred_label_idx = int(clf.predict(x_in)[0])
        pred_class_name = class_names[pred_label_idx]

        confidence = None
        if hasattr(clf, "predict_proba"):
            probs = clf.predict_proba(x_in)[0]
            confidence = round(float(probs[pred_label_idx]) * 100, 1)

        predictions.append({
            "model": model_name,
            "predicted_class": pred_class_name,
            "predicted_index": pred_label_idx,
            "confidence": confidence
        })

    return {
        "input_features": {
            "study_hours": study_hours,
            "attendance": attendance,
            "assignments": assignments,
            "prev_score": prev_score
        },
        "model_benchmarks": results,
        "class_names": class_names,
        "sample_predictions": predictions
    }
