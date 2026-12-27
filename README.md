# Machine Learning

21 executed notebooks covering the traditional machine-learning workflow from data preparation to a complete project design.

[Run a notebook](CONTRIBUTING.md) · [Algorithm reference](ALGORITHM_REFERENCE.md)

## Workflow

```text
question → data → inspection → preparation → baseline → model → validation → test → analysis
```

Every notebook states the problem, identifies the target and features, documents the dataset, uses a reproducible split, fits preprocessing on training data only, compares against a baseline, reports metrics and includes the executed cell outputs. Raw datasets and credentials stay out of the repository.

## Roadmap

| Day | Topic | Project |
| ---: | --- | --- |
| 01 | Linear Regression | House-price prediction |
| 02 | Logistic Regression | Customer churn classification |
| 03 | K-Nearest Neighbors | Iris species classification |
| 04 | Decision Tree | Loan approval classification |
| 05 | Random Forest | Flight-delay classification |
| 06 | Naive Bayes | News-category classification |
| 07 | Support Vector Machine | Handwritten-digit classification |
| 08 | K-Means | Customer segmentation |
| 09 | Principal Component Analysis | High-dimensional data visualisation |
| 10 | Problem framing and dataset documentation | Turn a business question into an ML specification |
| 11 | Exploratory data analysis | Find distributions, relationships and data-quality issues |
| 12 | Missing values, outliers and encoding | Build a robust cleaning pipeline |
| 13 | Scaling and preprocessing pipelines | Compare raw and transformed features |
| 14 | Feature engineering and selection | Improve a baseline with meaningful features |
| 15 | Train, validation and test splits | Measure generalisation without leakage |
| 16 | Cross-validation and metrics | Choose metrics that match the decision |
| 17 | Hyperparameter tuning | Select a model using a reproducible search |
| 18 | Imbalanced data and error analysis | Set thresholds and investigate costly errors |
| 19 | Explainability, fairness and limits | Audit predictions and communicate uncertainty |
| 20 | End-to-end project design | Turn an experiment into a deliverable |
| 21 | End-to-end ML project design | Plan a complete traditional ML solution |

## Progress

<!-- index -->
**0 / 21 notebooks** · 9 algorithms · 12 concepts

Next study · Linear regression

### Explore by folder

- [Supervised](Supervised/)
- [Unsupervised](Unsupervised/)
<!-- index -->

## Repository layout

```text
Machine_Learning/
├── Supervised/
│   ├── Linear-Regression/
│   │   └── Day-01-project.ipynb
│   └── <algorithm-or-concept>/
│       └── Day-XX-project.ipynb
├── Unsupervised/
│   ├── K-Means/
│   │   └── Day-08-project.ipynb
│   └── <algorithm-or-concept>/
│       └── Day-XX-project.ipynb
├── ALGORITHM_REFERENCE.md
├── CONTRIBUTING.md
├── index.py
├── requirements.txt
└── .github/workflows/notebooks.yml
```

Each notebook belongs to one learning track, uses the `Day-XX-project.ipynb` naming convention and keeps its executed outputs in the committed file.\n## Start here\n\n1. Read [ALGORITHM_REFERENCE.md](ALGORITHM_REFERENCE.md) for the theory and formulas.\n2. Follow the roadmap from Day 01 in order.\n3. Run the notebook locally with the dependencies in [requirements.txt](requirements.txt).\n4. Compare the baseline, validation result and held-out test result.\n5. Read the conclusion and limitations before using a model in a new problem.\n\n## Project standard\n\nEvery notebook must contain a problem statement, dataset source, data dictionary, exploratory analysis, leakage-safe preprocessing, baseline, model, metrics, plots, error analysis and a plain-language conclusion. Notebook outputs must be saved in the committed file. Raw datasets, credentials and generated environments do not belong in Git.\n\n## Contributing\n\nUse [CONTRIBUTING.md](CONTRIBUTING.md) for the notebook naming, execution and review requirements.\n