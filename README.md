# Student Exam Performance Predictor
A machine-learning portfolio project demonstrating reproducible synthetic-data generation, Random Forest regression with scikit-learn, held-out evaluation, model export, and browser-side inference.
**Live website:** [Student Exam Performance Predictor](https://prasiddhij.github.io/student-exam-performance-predictor/)
> **Important:** This is an educational demonstration built with synthetic data. Its predictions and evaluation metrics must not be treated as validated estimates of real students' examination performance.
## Project overview
The application accepts five inputs: weekly study hours, attendance percentage, previous-semester CGPA, average nightly sleep hours, and extracurricular participation.

The Python training pipeline fits a `sklearn.ensemble.RandomForestRegressor` and exports its fitted decision-tree structures as JSON. The static website loads that JSON and traverses the trees in JavaScript to calculate the forest's mean prediction. This is inference using the fitted scikit-learn model, not a separately written score formula.

## Application preview

**[Open the live predictor](https://prasiddhij.github.io/student-exam-performance-predictor/)** to interact with the browser-based prediction interface.

## System architecture

```mermaid
flowchart TD
    A[generate_dataset.py] --> B[Synthetic CSV data]
    B --> C[train_model.py]
    C --> D[RandomForestRegressor]
    D --> E[Held-out evaluation]
    D --> F[Export fitted trees to JSON]
    E --> G[artifacts/metrics.json]
    F --> H[artifacts/random_forest_model.json]
    H --> I[inference.js]
    G --> I
    J[Browser input form] --> I
    I --> K[Tree traversal and mean prediction]
    K --> L[Displayed estimate]
```

## Implementation and design decisions

- **Reproducibility:** the data generator and train/test split use fixed seeds so the workflow can be repeated.
- **Real model inference:** Python trains the scikit-learn Random Forest. The frontend traverses the exported fitted trees and averages their leaf predictions; it does not substitute a hand-written score equation.
- **Static deployment:** exporting the fitted tree structures allows browser-side inference on GitHub Pages without a continuously running Python server.
- **Evaluation transparency:** MAE, RMSE and R² are stored with the training metadata and displayed with an explicit synthetic-data caveat.
- **Responsible scope:** generated labels and test metrics describe this artificial dataset only. They are not evidence of real-world predictive validity and must not be used for decisions about real students.

## Engineering contribution

The implementation brings together deterministic data generation, model training, held-out evaluation, model serialization, JavaScript inference and automated tests. The model card documents intended use, data provenance and limitations.

## Machine-learning pipeline

1. **Generate data:** `generate_dataset.py` creates 1,600 synthetic records by default, using NumPy's random generator with seed `2026`.
2. **Split data:** `train_model.py` uses an 80/20 train/test split with `random_state=42`.
3. **Train model:** A `RandomForestRegressor` is fitted using 10 trees, maximum depth 5, minimum leaf size 15, and a fixed random state.
4. **Evaluate:** The script calculates MAE, RMSE, and R² on the held-out test partition.
5. **Export:** The fitted model is written to `artifacts/random_forest_model.json`. A compressed Base64 copy is also generated at `artifacts/random_forest_model.json.gz.b64`. Evaluation details are written to `artifacts/metrics.json`.
6. **Infer:** `inference.js` loads the JSON model and metrics, validates the model structure, traverses each fitted tree for the supplied inputs, and averages the tree outputs.

## Held-out evaluation

The currently committed evaluation file reports:

| Metric | Result |
| --- | ---: |
| MAE | 5.5894 |
| RMSE | 7.0400 |
| R² | 0.8420 |

The evaluation used 1,280 training rows and 320 test rows from the 1,600-row synthetic dataset.

- **MAE** is the average absolute difference between predicted and generated test labels.
- **RMSE** is the square root of the average squared prediction error; it gives larger errors more influence.
- **R²** describes the proportion of variance explained relative to the test-set target mean.

These values describe performance on this generated dataset only. They are not evidence that the model will achieve similar results on real examination data.

## Run locally

Use Python 3.10 or newer.

```bash
git clone https://github.com/prasiddhij/student-exam-performance-predictor.git
cd student-exam-performance-predictor

python -m pip install -r requirements.txt
python generate_dataset.py
python train_model.py
pytest -q

python -m http.server 8000
```

Open http://localhost:8000 in a browser. Use a local HTTP server rather than opening `index.html` directly, because the frontend fetches the model and metrics files.

To generate a different deterministic dataset, provide a row count and seed:

```bash
python generate_dataset.py --rows 2000 --seed 123
```

The training script also accepts custom input and output paths:

```bash
python train_model.py --data data/student_performance.csv \
  --model-output artifacts/random_forest_model.json \
  --metrics-output artifacts/metrics.json
```

After retraining, publish the updated model JSON and metrics JSON alongside the website. The frontend uses `artifacts/random_forest_model.json` and `artifacts/metrics.json`.

## Repository structure

| File or directory | Description |
| --- | --- |
| `index.html` | Predictor interface |
| `inference.js` | Browser-side loading, validation, and inference using exported fitted trees |
| `generate_dataset.py` | Reproducible synthetic dataset generator |
| `train_model.py` | Random Forest training, evaluation, and model export |
| `data/` | Dataset output location and its documentation |
| `artifacts/random_forest_model.json` | Fitted tree structures used by the frontend |
| `artifacts/random_forest_model.json.gz.b64` | Compressed copy of the exported model |
| `artifacts/metrics.json` | Held-out metrics and training-split metadata |
| `requirements.txt` | Python dependencies |
| `tests/test_pipeline.py` | Dataset and training/export tests |
| `docs/MODEL_CARD.md` | Intended use, synthetic-data provenance, and limitations |
| `.github/workflows/train-model.yml` | GitHub Actions workflow for regenerating training artifacts |

## Synthetic-data limitations and responsible use

The dataset is entirely artificial. Its target score is generated by a hand-designed mathematical relationship plus random noise; it is not derived from real student records or observed examination results.

Consequently:

- The model learns patterns intentionally encoded in the data generator, not independently established educational relationships.
- Test-set metrics measure agreement with synthetic labels from the same generator. They do not establish real-world accuracy, reliability, or generalisation.
- The generated feature ranges and distributions may not represent any school, college, course, examination, or student population.
- Relevant influences are omitted, including course and examination difficulty, teaching quality, prior preparation, access to resources, accommodations, and many personal or institutional circumstances.
- Associations in generated data do not establish causation. Changing an input in the interface does not prove that changing that factor will cause a particular examination result.
- A single random train/test split does not establish subgroup fairness, uncertainty, temporal stability, or external validity.

**Do not use this project to grade, rank, screen, admit, or make scholarship, disciplinary, or other consequential decisions about real students.** Do not enter identifying or sensitive personal information.

See [`docs/MODEL_CARD.md`](docs/MODEL_CARD.md) for the model's purpose, intended use, and limitations.

## Deployment notes

The frontend is designed for static GitHub Pages hosting. A continuously running Python inference server is not required: Python trains and exports the model, while the browser evaluates the exported fitted trees.

When changing the generator, model parameters, or training data:

1. Regenerate the dataset.
2. Run the training script.
3. Run the tests.
4. Publish the regenerated `artifacts/random_forest_model.json` and `artifacts/metrics.json` with the site.
5. Confirm that the deployed site is loading the current artifacts, rather than a cached older copy.

## Academic workspace

The browser application now includes an academic workspace alongside the original predictor:

- Prediction history saved locally after an explicit prediction request.
- Descriptive history chart and CSV export.
- SGPA average calculator with optional credit weighting.
- Revision planner with due dates and completion tracking.
- Short practice quiz covering regression and responsible ML.
- Research panel comparing a mean baseline, linear regression, Random Forest, Extra Trees and Gradient Boosting on the same synthetic holdout split.
- Permutation feature-importance diagnostics for the Random Forest.
- Dark theme and responsive workspace layout.

The additional tools run in the browser except the reproducible model-comparison script. GitHub Actions regenerates the research artifacts alongside the existing model artifacts. Planner and prediction history are stored in browser local storage and are not sent to a server by the feature module.

The comparison metrics and feature importance are based only on synthetic labels. They are not evidence of real-world performance or causal relationships. The live prediction model remains the original exported scikit-learn Random Forest. See [Academic workspace notes](docs/ACADEMIC_WORKSPACE.md).

## Tests

Run the automated checks with:

```bash
pytest -q
```

The tests cover deterministic dataset generation, feature and target ranges, and the training script's model and metrics exports.

## Attribution

Created by **Prasiddhi B**.

## Latest website updates: academic workspace

The browser application now extends the original Random Forest predictor with:

- Prediction history, descriptive trend view and CSV export.
- Revision planner with target dates and completion tracking.
- SGPA average calculator with optional credit weighting.
- Practice quiz covering regression, evaluation and responsible machine learning.
- Model comparisons and permutation feature-importance diagnostics on synthetic data.
- Responsive workspace presentation and dark theme.

Prediction history and planner entries are stored in browser localStorage on the current device. Research metrics and feature-importance values are based on synthetic data and are not evidence of real-world educational validity. The live prediction continues to use the exported fitted Random Forest described above. See [Academic workspace notes](docs/ACADEMIC_WORKSPACE.md).

## Attribution

Created by **Prasiddhi B**.
