# Reproduce a study

Use Python 3.12 in a virtual environment. Run `python -m pip install -r requirements.txt jupyterlab`, then `jupyter lab`. Open the study and restart the kernel to run all cells. Each notebook downloads its named public Kaggle dataset. Keep credentials and raw data outside Git.

## Publish a study

1. Branch from main as `feature/day-01-short-name`, substituting the two-digit day. Add one notebook such as `Supervised/Linear-Regression/Day-01-delivery-time.ipynb`. Use the final task to choose the track for combined models.
2. State the question, source and dataset version. Explain the math with symbols and a small calculation. Show cleaning, baseline, evaluation, plots, failure cases and limitations. Fit transformations on training data only.
3. End with a code cell printing one computed summary such as `print(f"RESULT: MAE {mae:.2f} minutes")`. No empty code cells. Push the branch and wait for Notebook checks to execute it and commit outputs plus the README. Run `python index.py` locally to rebuild the index from executed notebooks.
4. Inspect the saved results before opening the PR. Include the dataset link, method, comparison and caveats. Confirm validation passes on the latest commit before merging. Pull any generated commit before making further edits.
