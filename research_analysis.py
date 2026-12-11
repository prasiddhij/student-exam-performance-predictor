"""Compare regression baselines on one reproducible synthetic holdout split."""
from pathlib import Path
import json
import numpy as np
import pandas as pd
from sklearn.dummy import DummyRegressor
from sklearn.ensemble import ExtraTreesRegressor, GradientBoostingRegressor, RandomForestRegressor
from sklearn.inspection import permutation_importance
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
from sklearn.model_selection import train_test_split

ROOT = Path(__file__).resolve().parent
DATA = ROOT / "data/student_performance.csv"
OUT = ROOT / "artifacts"

def main():
    frame = pd.read_csv(DATA)
    features = ["study_hours_per_week", "attendance_percent", "previous_sem_cgpa",
                "sleep_hours_per_night", "extracurricular"]
    X_train, X_test, y_train, y_test = train_test_split(
        frame[features], frame["final_exam_score"], test_size=.2, random_state=42)
    models = [
        ("Mean baseline", DummyRegressor(strategy="mean")),
        ("Linear regression", LinearRegression()),
        ("Random forest", RandomForestRegressor(n_estimators=100, max_depth=5, min_samples_leaf=15, random_state=42, n_jobs=-1)),
        ("Extra trees", ExtraTreesRegressor(n_estimators=100, max_depth=5, min_samples_leaf=15, random_state=42, n_jobs=-1)),
        ("Gradient boosting", GradientBoostingRegressor(n_estimators=100, max_depth=2, learning_rate=.05, random_state=42)),
    ]
    results, forest = [], None
    for name, model in models:
        model.fit(X_train, y_train)
        pred = model.predict(X_test)
        results.append({"name": name, "mae": float(mean_absolute_error(y_test, pred)),
                        "rmse": float(np.sqrt(mean_squared_error(y_test, pred))),
                        "r2": float(r2_score(y_test, pred))})
        if name == "Random forest":
            forest = model
    perm = permutation_importance(forest, X_test, y_test, n_repeats=10,
                                  random_state=42, scoring="neg_mean_absolute_error")
    importance = [{"name": name, "importance": float(max(0, value))}
                  for name, value in zip(features, perm.importances_mean)]
    total = sum(x["importance"] for x in importance)
    if total:
        for item in importance:
            item["importance"] /= total
    OUT.mkdir(exist_ok=True)
    (OUT / "model_comparison.json").write_text(json.dumps({
        "data_kind": "synthetic", "split_seed": 42, "train_rows": len(X_train),
        "test_rows": len(X_test), "models": results}, indent=2) + "\n")
    (OUT / "feature_importance.json").write_text(json.dumps({
        "method": "permutation importance on held-out synthetic test data",
        "features": importance}, indent=2) + "\n")
    print(json.dumps(results, indent=2))

if __name__ == "__main__":
    main()
