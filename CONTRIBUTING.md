# Contributing

Keep each study reproducible and easy to review.

## Add a study

- Use the day-based filename `Day-XX-project.ipynb`.
- Place algorithm and concept studies under `Supervised/` or `Unsupervised/`.
- Keep the dataset source, assumptions and data dictionary in the notebook.
- Fit preprocessing only on training data.
- Compare against a simple baseline and report appropriate metrics.
- Execute every cell before opening a pull request so outputs remain visible on GitHub.
- Do not commit raw datasets, credentials, virtual environments or notebook checkpoints.

Run `python index.py` locally before submitting a change.

## Review checklist

- [ ] The notebook runs from a clean environment.
- [ ] Results are reproducible with fixed seeds where applicable.
- [ ] The README index is unchanged or intentionally refreshed.
- [ ] Limitations and failure cases are documented.

## Execute and index

Use Python 3.12 in a virtual environment. Run `python -m pip install -r requirements.txt` and `jupyter lab` from the repository root.

Use a branch such as `feature/day-01-house-prices` and a path such as `Supervised/Linear-Regression/Day-01-house-prices.ipynb`. End the final code cell with a computed summary such as `print(f"RESULT: MAE {mae:.2f}")`. Run all cells, save and run `python index.py`. Inspect the workflow's output commit before opening a pull request.
