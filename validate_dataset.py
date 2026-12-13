"""Validate a student dataset against the predictor's documented schema."""
from pathlib import Path
import argparse
import json
import pandas as pd

FEATURES = ["study_hours_per_week", "attendance_percent", "previous_sem_cgpa",
            "sleep_hours_per_night", "extracurricular"]
TARGET = "final_exam_score"
RANGES = {
    "study_hours_per_week": (0, 40),
    "attendance_percent": (50, 100),
    "previous_sem_cgpa": (4, 10),
    "sleep_hours_per_night": (4, 9),
    "extracurricular": (0, 1),
    "final_exam_score": (0, 100),
}

def validate_frame(frame: pd.DataFrame) -> dict:
    required = FEATURES + [TARGET]
    missing_columns = sorted(set(required) - set(frame.columns))
    if missing_columns:
        raise ValueError(f"Missing required columns: {missing_columns}")
    data = frame[required].copy()
    for column in required:
        data[column] = pd.to_numeric(data[column], errors="coerce")
    missing_values = int(data.isna().sum().sum())
    if missing_values:
        raise ValueError(f"Found {missing_values} missing or non-numeric values.")
    if not data.apply(lambda col: col.map(lambda x: pd.notna(x) and abs(float(x)) != float("inf"))).all().all():
        raise ValueError("Dataset contains infinite values.")
    out_of_range = {}
    for column, (low, high) in RANGES.items():
        count = int((~data[column].between(low, high)).sum())
        if count:
            out_of_range[column] = {"count": count, "allowed": [low, high]}
    if out_of_range:
        raise ValueError(f"Values outside documented ranges: {out_of_range}")
    if not data["extracurricular"].isin([0, 1]).all():
        raise ValueError("extracurricular must contain only 0 or 1.")
    duplicates = int(data.duplicated().sum())
    if len(data) < 100:
        raise ValueError("At least 100 complete rows are required for this workflow.")
    return {"valid": True, "rows": int(len(data)), "columns": required,
            "duplicate_rows": duplicates, "missing_values": missing_values,
            "target_min": float(data[TARGET].min()), "target_max": float(data[TARGET].max()),
            "target_mean": float(data[TARGET].mean())}

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--data", type=Path, required=True)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    report = validate_frame(pd.read_csv(args.data))
    report["source_file"] = args.data.name
    rendered = json.dumps(report, indent=2)
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(rendered + "\n")
    print(rendered)

if __name__ == "__main__":
    main()
