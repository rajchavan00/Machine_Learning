# Machine Learning

21 executed notebooks covering the traditional machine-learning workflow from data preparation to a real-world capstone.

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
| 21 | Capstone: real-world ML solution | Identify a real problem and solve it end to end |

## Progress

<!-- index -->
**0 / 21 notebooks** · 9 algorithms · 11 concepts · 1 capstone

Next study · Linear regression

### Explore by folder

- [Supervised](Supervised/)
- [Unsupervised](Unsupervised/)
<!-- index -->

## Repository layout

```text
Supervised/<algorithm-or-concept>/Day-XX-project.ipynb
Unsupervised/<algorithm-or-concept>/Day-XX-project.ipynb
Capstone/Day-21-real-world-solution.ipynb
ALGORITHM_REFERENCE.md
CONTRIBUTING.md
requirements.txt
```

The capstone must define a real problem and success metric, justify its public dataset, build a baseline, compare suitable traditional models, prevent leakage, tune on validation data, evaluate on held-out data, analyse errors and state a practical recommendation.
