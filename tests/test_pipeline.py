import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import json
import pandas as pd
import pytest
from generate_dataset import generate_dataset
from validate_dataset import validate_frame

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

def test_schema_validator_accepts_generator_output():
    report = validate_frame(generate_dataset(200, 19))
    assert report["valid"] is True
    assert report["rows"] == 200
    assert report["missing_values"] == 0

def test_schema_validator_rejects_missing_and_invalid_values():
    frame = generate_dataset(200, 19)
    with pytest.raises(ValueError, match="Missing required columns"):
        validate_frame(frame.drop(columns=["attendance_percent"]))
    frame.loc[0, "attendance_percent"] = 120
    with pytest.raises(ValueError, match="outside documented ranges"):
        validate_frame(frame)

def test_schema_validator_rejects_missing_values():
    frame = generate_dataset(200, 19)
    frame.loc[0, "final_exam_score"] = float("nan")
    with pytest.raises(ValueError, match="missing or non-numeric"):
        validate_frame(frame)

def test_training_pipeline_exports_model_and_cross_validation(tmp_path):
    import subprocess
    data_path = tmp_path / "students.csv"
    model_path = tmp_path / "model.json"
    metrics_path = tmp_path / "metrics.json"
    generate_dataset(300, 123).to_csv(data_path, index=False)
    root = Path(__file__).resolve().parents[1]
    subprocess.run([
        sys.executable, str(root / "train_model.py"),
        "--data", str(data_path), "--model-output", str(model_path),
        "--metrics-output", str(metrics_path), "--data-kind", "synthetic",
        "--data-source", "pytest-generated fixture"
    ], check=True, capture_output=True, text=True)
    model = json.loads(model_path.read_text())
    metrics = json.loads(metrics_path.read_text())
    assert model["model_type"] == "sklearn.ensemble.RandomForestRegressor"
    assert model["estimator_count"] == 100
    assert len(model["trees"]) == 100
    assert (tmp_path / "model.json.gz.b64").exists()
    assert {"mae", "rmse", "r2", "cross_validation"}.issubset(metrics)
    assert metrics["cross_validation"]["folds"] == 5
    assert metrics["data_kind"] == "synthetic"

def test_batch_page_and_script_are_present():
    root = Path(__file__).resolve().parents[1]
    assert (root / "batch.html").exists()
    script = (root / "batch.js").read_text()
    assert "Maximum batch size" in script
    assert "predicted_exam_score" in script
