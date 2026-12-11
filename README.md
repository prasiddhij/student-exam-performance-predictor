

## Current website release: academic intelligence workspace

The deployed browser application extends the original Random Forest predictor with an academic workspace while retaining the original prediction flow. The additional areas include:

- **Prediction history:** locally saved prediction records, a descriptive trend view and CSV export.
- **Academic planning:** revision tasks with target dates and completion tracking.
- **Academic calculations:** SGPA averages with optional credit weighting.
- **Learning practice:** a short quiz covering regression, evaluation and responsible machine learning.
- **Model research:** comparisons of baseline and ensemble regressors on the same synthetic holdout data, plus permutation feature-importance diagnostics.
- **Interface preferences:** responsive workspace presentation and a dark theme.

The workspace is browser-based; prediction history and planner entries are stored in localStorage on the current device. Model-comparison results and feature-importance values are derived from synthetic data and must not be interpreted as validated educational findings. The live prediction still uses the exported fitted Random Forest described above. See [Academic workspace notes](docs/ACADEMIC_WORKSPACE.md) and the model card for scope and limitations.
