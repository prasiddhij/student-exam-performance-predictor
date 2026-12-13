# Data validation and external evaluation protocol

## Canonical input schema

A CSV supplied to the training pipeline must contain these exact columns:

| Column | Meaning | Accepted range |
|---|---|---:|
| study_hours_per_week | Weekly study hours | 0–40 |
| attendance_percent | Attendance percentage | 50–100 |
| previous_sem_cgpa | Previous semester CGPA | 4–10 |
| sleep_hours_per_night | Average nightly sleep hours | 4–9 |
| extracurricular | Binary indicator (no=0, yes=1) | 0 or 1 |
| final_exam_score | Observed examination score | 0–100 |

At least 100 complete rows are required by the current validation utility. Rows with missing, non-numeric, infinite or out-of-range values are rejected rather than silently imputed. Duplicate rows are reported for review.

## Validate before training

```bash
python validate_dataset.py --data path/to/your_dataset.csv --output artifacts/dataset_validation.json
python train_model.py --data path/to/your_dataset.csv --data-kind external --data-source "Dataset title, version, publisher and licence"
python research_analysis.py --data path/to/your_dataset.csv --data-kind external
pytest -q
```

The external dataset must be lawfully obtained and its licence must permit the intended use. Record its title, publisher, version, access date, licence, target definition, population, collection period and any preprocessing. Do not commit private student records or identifying information. Use a de-identified, appropriately authorised dataset and keep it outside the public repository unless redistribution is explicitly permitted.

The current browser predictor has a fixed feature schema and target interpretation. Do not map unrelated columns into these names merely to make a file pass validation. Confirm that the source variables have compatible definitions and units. In particular, an observed final score must be on the stated 0–100 scale and correspond to the intended prediction horizon.

## Evaluation design

The training script reserves a fixed 20% holdout test partition and performs shuffled five-fold cross-validation only within the remaining training partition. Report holdout MAE, RMSE and R² alongside the cross-validation mean and standard deviation. The research comparison applies the same split and folds to a mean baseline, linear regression, Random Forest, Extra Trees and Gradient Boosting.

The holdout set must not be used to select features, tune hyperparameters or choose a model. For serious external evaluation, preserve a separate institution, course, cohort or later time period as an untouched external test set. If records are clustered by institution or student, use group-aware splitting so related observations cannot leak across partitions. If prediction is intended for future terms, use chronological validation.

## Interpretation and limitations

Permutation importance is measured on the held-out partition and describes how much a fitted model relies on a feature under the chosen metric and dataset. It is not causal evidence, does not explain an individual prediction and can be misleading when features are correlated.

The reported standard deviation across folds describes variation across those folds, not an individual student's prediction uncertainty. The project does not claim calibrated prediction intervals or validated early-warning classifications.

Synthetic metrics and rankings remain demonstrations of the programmed data-generating process. They must never be presented as evidence of accuracy on real students. External data results are only as representative and reliable as their source, target definition and sampling design.

## Responsible use

This project is a learning and research prototype. It must not be used to grade, rank, admit, screen, discipline, allocate scholarships or make other consequential decisions about students. Avoid sensitive attributes and unnecessary personal data. Predictions must not replace professional judgement or student support.
