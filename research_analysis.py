"""Compare regressors with a holdout test and 5-fold CV; report permutation importance."""
from pathlib import Path
import argparse
import json
import numpy as np
import pandas as pd
from sklearn.dummy import DummyRegressor
from sklearn.ensemble import ExtraTreesRegressor, GradientBoostingRegressor, RandomForestRegressor
from sklearn.inspection import permutation_importance
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
from sklearn.model_selection import KFold, cross_validate, train_test_split

ROOT = Path(__file__).resolve().parent
DATA = ROOT / "data/student_performance.csv"
OUT = ROOT / "artifacts"
FEATURES = ["study_hours_per_week", "attendance_percent", "previous_sem_cgpa",
            "sleep_hours_per_night", "extracurricular"]

def model_catalog():
    return [
        ("Mean baseline", DummyRegressor(strategy="mean")),
        ("Linear regression", LinearRegression()),
        ("Random forest", RandomForestRegressor(n_estimators=100, max_depth=7,
            min_samples_leaf=10, random_state=42, n_jobs=-1)),
        ("Extra trees", ExtraTreesRegressor(n_estimators=100, max_depth=7,
            min_samples_leaf=10, random_state=42, n_jobs=-1)),
        ("Gradient boosting", GradientBoostingRegressor(n_estimators=100,
            max_depth=2, learning_rate=.05, random_state=42)),
    ]

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--data", type=Path, default=DATA)
    parser.add_argument("--data-kind", choices=["synthetic", "external"], default="synthetic")
    args = parser.parse_args()
    frame = pd.read_csv(args.data)
    X, y = frame[FEATURES], frame["final_exam_score"]
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=.2, random_state=42)
    cv = KFold(n_splits=5, shuffle=True, random_state=42)
    results, forest = [], None
    for name, model in model_catalog():
        model.fit(X_train, y_train)
        pred = model.predict(X_test)
        cv_result = cross_validate(model, X_train, y_train, cv=cv,
            scoring={"mae":"neg_mean_absolute_error",
                     "rmse":"neg_root_mean_squared_error","r2":"r2"},
            n_jobs=1, return_train_score=False)
        results.append({
            "name": name,
            "mae": float(mean_absolute_error(y_test, pred)),
            "rmse": float(np.sqrt(mean_squared_error(y_test, pred))),
            "r2": float(r2_score(y_test, pred)),
            "cv": {
                "mae_mean": float(-cv_result["test_mae"].mean()),
                "mae_std": float(cv_result["test_mae"].std()),
                "rmse_mean": float(-cv_result["test_rmse"].mean()),
                "rmse_std": float(cv_result["test_rmse"].std()),
                "r2_mean": float(cv_result["test_r2"].mean()),
                "r2_std": float(cv_result["test_r2"].std())}})
        if name == "Random forest":
            forest = model
    perm = permutation_importance(forest, X_test, y_test, n_repeats=20,
        random_state=42, scoring="neg_mean_absolute_error")
    importance = [{"name": name, "importance_mean": float(value),
                   "importance_std": float(std)}
        for name, value, std in zip(FEATURES, perm.importances_mean, perm.importances_std)]
    total = sum(max(0, x["importance_mean"]) for x in importance)
    for item in importance:
        item["normalised_share"] = max(0, item["importance_mean"]) / total if total else 0.0
        item["importance"] = item["normalised_share"]
    OUT.mkdir(exist_ok=True)
    (OUT / "model_comparison.json").write_text(json.dumps({
        "data_kind":args.data_kind, "source_file":args.data.name, "split_seed":42, "cv_method":"5-fold shuffled KFold on training partition",
        "train_rows":len(X_train), "test_rows":len(X_test), "models":results,
        "interpretation":"Holdout and CV results describe synthetic labels only; model rankings may not transfer to real populations."
    }, indent=2)+"\n")
    (OUT / "feature_importance.json").write_text(json.dumps({
        "method":"permutation importance on held-out test data; 20 repeats", "data_kind":args.data_kind,
        "features":importance,
        "caveat":"Importance measures model reliance under this dataset and metric. It is not causal evidence or an individual explanation."
    }, indent=2)+"\n")
    print(json.dumps(results, indent=2))

if __name__ == "__main__":
    main()
