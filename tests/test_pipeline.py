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
