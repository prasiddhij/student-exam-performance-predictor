# Model card: Student Exam Performance Predictor

## Purpose
An educational portfolio demonstration of a regression workflow. It is not an admissions, grading, scholarship, disciplinary, or student-support decision system.

## Model and inference
A `sklearn.ensemble.RandomForestRegressor` is trained on weekly study hours, attendance, previous-semester CGPA, nightly sleep hours, and extracurricular participation. The target is a synthetic examination score from 0–100. Training uses a fixed 80/20 split (`random_state=42`). The fitted scikit-learn tree structures are exported to JSON and traversed in the browser; each tree's leaf prediction is averaged to produce the Random Forest prediction.

## Synthetic-data limitations
Every row is generated programmatically. The data are not observations from students, schools, colleges, examination boards, or any real institution. The target is generated from a hand-designed mathematical relationship plus random noise.

- The model learns assumptions embedded in the generator, not empirically established determinants of academic achievement.
- Test metrics measure agreement with synthetic labels from the same generator. They do not establish real-world validity or generalisation.
- Feature distributions, target equation, noise, and value ranges may not represent any population.
- Important factors are omitted, including course difficulty, assessment design, prior preparation, resources, teaching quality, disability accommodations, language, and socioeconomic context.
- Correlation in this generated dataset is not causation. Slider changes do not show that changing a behaviour will cause a particular score.
- One random split does not measure uncertainty, subgroup performance, temporal drift, or external validity.

## Intended use
Learning and demonstrating data generation, train/test splitting, regression, metrics, model export, and inference.

## Out-of-scope use
Do not use this output to evaluate or rank real students, predict an individual's academic future, allocate opportunities, or make educational decisions. Do not enter identifying or sensitive student information.

## Reproduce
```bash
python -m pip install -r requirements.txt
python generate_dataset.py
python train_model.py
pytest -q
```

The committed metrics are from the documented generator and fixed split. Small numerical differences may occur across library versions.
