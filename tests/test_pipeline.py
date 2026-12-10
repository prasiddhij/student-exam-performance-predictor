import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from generate_dataset import generate_dataset

def test_dataset_is_reproducible():
    assert generate_dataset(200, 123).equals(generate_dataset(200, 123))

def test_dataset_schema_and_ranges():
    frame = generate_dataset(200, 7)
    assert len(frame) == 200
    assert frame["study_hours_per_week"].between(0, 40).all()
    assert frame["attendance_percent"].between(50, 100).all()
    assert frame["previous_sem_cgpa"].between(4, 10).all()
    assert frame["sleep_hours_per_night"].between(4, 9).all()
    assert frame["extracurricular"].isin([0, 1]).all()
    assert frame["final_exam_score"].between(0, 100).all()

def test_training_pipeline_exports_model_and_metrics(tmp_path):
    import json
    import subprocess
    data_path = tmp_path / "students.csv"
    model_path = tmp_path / "model.json"
    metrics_path = tmp_path / "metrics.json"
    generate_dataset(200, 123).to_csv(data_path, index=False)
    root = Path(__file__).resolve().parents[1]
    subprocess.run([
        sys.executable, str(root / "train_model.py"),
        "--data", str(data_path),
        "--model-output", str(model_path),
        "--metrics-output", str(metrics_path),
    ], check=True, capture_output=True, text=True)
    model = json.loads(model_path.read_text())
    metrics = json.loads(metrics_path.read_text())
    assert model["model_type"] == "sklearn.ensemble.RandomForestRegressor"
    assert model["estimator_count"] == 10
    assert len(model["trees"]) == 10
    assert (tmp_path / "model.json.gz.b64").exists()
    assert {"mae", "rmse", "r2"}.issubset(metrics)
