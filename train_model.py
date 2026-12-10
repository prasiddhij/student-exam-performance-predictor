"""Train, evaluate, and export a scikit-learn Random Forest for browser inference."""
from pathlib import Path
import argparse
import base64
import gzip
import json
import numpy as np
import pandas as pd
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
from sklearn.model_selection import train_test_split

FEATURES = ["study_hours_per_week", "attendance_percent", "previous_sem_cgpa",
            "sleep_hours_per_night", "extracurricular"]
TARGET = "final_exam_score"
SEED = 42

def export_forest(model: RandomForestRegressor) -> dict:
    """Export fitted sklearn tree arrays; the browser traverses these exact trees."""
    trees = []
    for estimator in model.estimators_:
        tree = estimator.tree_
        trees.append({
            "left": tree.children_left.tolist(),
            "right": tree.children_right.tolist(),
            "feature": tree.feature.tolist(),
            "threshold": [float(x) for x in tree.threshold],
            "value": [float(x[0][0]) for x in tree.value],
        })
    return {"format_version": 1,
            "model_type": "sklearn.ensemble.RandomForestRegressor",
            "feature_names": FEATURES, "target_name": TARGET,
            "target_min": 0, "target_max": 100,
            "estimator_count": len(trees), "trees": trees}

def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--data", type=Path, default=Path("data/student_performance.csv"))
    parser.add_argument("--model-output", type=Path, default=Path("artifacts/random_forest_model.json"))
    parser.add_argument("--metrics-output", type=Path, default=Path("artifacts/metrics.json"))
    args = parser.parse_args()
    if not args.data.exists():
        raise FileNotFoundError(f"{args.data} not found. Run python generate_dataset.py first.")
    frame = pd.read_csv(args.data)
    required = FEATURES + [TARGET]
    missing = sorted(set(required) - set(frame.columns))
    if missing:
        raise ValueError(f"Dataset is missing required columns: {missing}")
    if frame[required].isna().any().any():
        raise ValueError("Dataset contains missing values.")
    X_train, X_test, y_train, y_test = train_test_split(
        frame[FEATURES], frame[TARGET], test_size=0.20, random_state=SEED)
    model = RandomForestRegressor(n_estimators=10, max_depth=5,
        min_samples_leaf=15, max_features=1.0, random_state=SEED, n_jobs=-1)
    model.fit(X_train, y_train)
    predictions = model.predict(X_test)
    metrics = {
        "mae": float(mean_absolute_error(y_test, predictions)),
        "rmse": float(np.sqrt(mean_squared_error(y_test, predictions))),
        "r2": float(r2_score(y_test, predictions)),
        "train_rows": int(len(X_train)), "test_rows": int(len(X_test)),
        "dataset_rows": int(len(frame)), "random_state": SEED,
        "model": "RandomForestRegressor", "estimators": 10,
        "max_depth": 5, "min_samples_leaf": 15, "data_kind": "synthetic",
        "synthetic_mean_score": float(frame[TARGET].mean()),
    }
    args.model_output.parent.mkdir(parents=True, exist_ok=True)
    args.metrics_output.parent.mkdir(parents=True, exist_ok=True)
    args.model_output.write_text(json.dumps(export_forest(model), separators=(",", ":")))
    args.metrics_output.write_text(json.dumps(metrics, indent=2) + "\\n")
    compressed = gzip.compress(args.model_output.read_bytes(), compresslevel=9, mtime=0)
    web_artifact = args.model_output.with_suffix(".json.gz.b64")
    web_artifact.write_text(base64.b64encode(compressed).decode("ascii"))
    print(json.dumps(metrics, indent=2))
    print(f"Exported fitted model to {args.model_output}")
    print(f"Exported static-site artifact to {web_artifact}")

if __name__ == "__main__":
    main()
