# Academic workspace

The browser application adds a local academic workspace beside the original Random Forest predictor.

- Prediction history and descriptive trend chart.
- SGPA average calculator with optional credit weighting.
- Revision task planner with due dates and completion tracking.
- Practice quiz about regression, evaluation and responsible ML.
- Model comparison and permutation feature-importance report.
- CSV export, dark theme and browser-local persistence.

Planner entries and prediction history are stored in local browser storage. They are not uploaded by this feature module. Do not enter identifying or sensitive student information.

Model comparisons and feature importance are calculated on synthetic data. They are educational diagnostics, not evidence of real-world predictive validity. Permutation importance is not causal evidence. This project does not provide calibrated individual confidence intervals.

Regenerate research artifacts with:

```bash
python generate_dataset.py
python train_model.py
python research_analysis.py
pytest -q
```
