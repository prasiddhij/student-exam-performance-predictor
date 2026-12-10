"""Generate a deterministic synthetic student-performance dataset."""
from pathlib import Path
import argparse
import numpy as np
import pandas as pd

SEED = 2026
DEFAULT_ROWS = 1600

def generate_dataset(rows: int = DEFAULT_ROWS, seed: int = SEED) -> pd.DataFrame:
    if rows < 100:
        raise ValueError("rows must be at least 100")
    rng = np.random.default_rng(seed)
    study = rng.uniform(0, 40, rows)
    attendance = rng.uniform(50, 100, rows)
    cgpa = rng.uniform(4, 10, rows)
    sleep = rng.uniform(4, 9, rows)
    extracurricular = rng.integers(0, 2, rows)
    noise = rng.normal(0, 5.0, rows)
    # Synthetic relationship for demonstration labels only.
    score = (12 + 0.72*study + 0.24*(attendance-50) + 4.4*(cgpa-4)
        + 2.0*sleep + 2.2*extracurricular
        - 0.035*np.maximum(0, study-30)**2
        - 0.65*np.maximum(0, 6-sleep)**2
        + 0.018*study*(attendance-50) + noise)
    score = np.clip(score, 0, 100)
    return pd.DataFrame({
        "study_hours_per_week": np.round(study, 2),
        "attendance_percent": np.round(attendance, 2),
        "previous_sem_cgpa": np.round(cgpa, 2),
        "sleep_hours_per_night": np.round(sleep, 2),
        "extracurricular": extracurricular.astype(int),
        "final_exam_score": np.round(score, 2),
    })

def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--rows", type=int, default=DEFAULT_ROWS)
    parser.add_argument("--seed", type=int, default=SEED)
    parser.add_argument("--output", type=Path, default=Path("data/student_performance.csv"))
    args = parser.parse_args()
    args.output.parent.mkdir(parents=True, exist_ok=True)
    frame = generate_dataset(args.rows, args.seed)
    frame.to_csv(args.output, index=False)
    print(f"Wrote {len(frame)} synthetic rows to {args.output} (seed={args.seed}).")

if __name__ == "__main__":
    main()
