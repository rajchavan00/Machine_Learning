# Machine Learning

A 21-day study plan for classical machine learning. The [progress index](#progress) links to completed notebooks.

[Run a notebook](CONTRIBUTING.md) · [Algorithm reference](ALGORITHM_REFERENCE.md)


## Project brief

- **Objective** — Work through 21 classical machine learning exercises in a reproducible notebook series.
- **Why it matters** — It is easier to revise a method when the problem, baseline and evaluation are in one place.
- **Approach** — Start with a simple baseline, fit on training data and document the errors after evaluation.
- **End goal** — Build a reference that helps explain when a method fits a problem and what its result means.

## Start here

Read the [supervised](Supervised/) and [unsupervised](Unsupervised/) guides for worked examples. Install [the dependencies](requirements.txt) with `python -m pip install -r requirements.txt`, then start `jupyter lab`.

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
| 10 | Data collection, problem framing and dataset documentation | Turn a business question into an ML specification |
| 11 | Exploratory data analysis | Find distributions, relationships and data-quality issues |
| 12 | Missing values and outliers | Build a robust cleaning pipeline |
| 13 | Categorical encoding | Compare encodings for categorical features |
| 14 | Scaling and preprocessing pipelines | Compare raw and transformed features |
| 15 | Feature engineering and selection | Improve a baseline with meaningful features |
| 16 | Train, validation and test splits | Measure generalisation without leakage |
| 17 | Cross-validation and metrics | Choose metrics that match the decision |
| 18 | Hyperparameter tuning | Select a model using a reproducible search |
| 19 | Imbalanced data and error analysis | Set thresholds and investigate costly errors |
| 20 | Explainability, fairness, reproducibility and limits | Audit predictions and communicate uncertainty |
| 21 | End-to-end ML project design | Plan a complete traditional ML solution |

## Progress

<!-- index -->
**6 / 21 notebooks** · 9 algorithms · 12 concepts

| Day | Problem | Track | Methods | Result |
| ---: | --- | --- | --- | --- |
| 01 | [House prices](Supervised/Linear-Regression/Day-01-house-prices.ipynb) | Supervised | Linear Regression | MAE 4.30 thousand USD |
| 02 | [Customer churn](Supervised/Logistic-Regression/Day-02-customer-churn.ipynb) | Supervised | Logistic Regression | ROC AUC 0.833 |
| 03 | [Iris species](Supervised/K-Nearest-Neighbors/Day-03-iris-species.ipynb) | Supervised | K Nearest Neighbors | Accuracy 1.000 |
| 04 | [Credit approval](Supervised/Decision-Tree/Day-04-credit-approval.ipynb) | Supervised | Decision Tree | Accuracy 0.913 |
| 05 | [Flight delay](Supervised/Random-Forest/Day-05-flight-delay.ipynb) | Supervised | Random Forest | Accuracy 0.770 |
| 06 | [News category](Supervised/Naive-Bayes/Day-06-news-category.ipynb) | Supervised | Naive Bayes | Accuracy 1.000 |

### Explore by folder

- [Supervised](Supervised/)
  - [Decision Tree](Supervised/Decision-Tree/)
  - [K Nearest Neighbors](Supervised/K-Nearest-Neighbors/)
  - [Linear Regression](Supervised/Linear-Regression/)
  - [Logistic Regression](Supervised/Logistic-Regression/)
  - [Naive Bayes](Supervised/Naive-Bayes/)
  - [Random Forest](Supervised/Random-Forest/)
- [Unsupervised](Unsupervised/)
<!-- index -->

## Notebook naming examples

```text
Machine_Learning/
├── Supervised/
│   ├── Linear-Regression/
│   │   └── Day-01-house-prices.ipynb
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

Each notebook belongs to one learning track, uses the `Day-XX-project.ipynb` naming convention and keeps its executed outputs in the committed file.
