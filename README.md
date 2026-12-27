# Machine Learning Study Book

21 days of machine learning · Kaggle problems, worked equations and reproducible Jupyter notebooks

**Raj Chavan** · [How to run a notebook](CONTRIBUTING.md) · [Algorithm reference](ALGORITHM_REFERENCE.md) · [Pull requests](https://github.com/rajchavan00/Machine_Learning/pulls)

This repository is a practical, beginner-friendly ML reference. Each study starts with a small Kaggle dataset and ends with a measured answer. Open a notebook to see the data, equations, plots, code and mistakes.

## How to study this repository

1. Read the algorithm chapter before opening its notebook.
2. Write the problem in one sentence and identify the target, features and learning type.
3. Build a simple baseline. A model is useful only when it improves on that baseline.
4. Split data before fitting preprocessing. Use a pipeline so test data cannot leak into training.
5. Train, tune on validation data, evaluate once on the held-out test set and explain the result.
6. Change one idea at a time. Record the score, graph and limitation so the experiment is reproducible.

## The ML workflow

```text
Question → data → inspect → clean → split → baseline → model → tune → test → explain
```

## Core vocabulary

| Term | Meaning |
| --- | --- |
| Feature `X` | An input column used to make a prediction. |
| Target `y` | The value or class the model must predict. |
| Training set | Examples used to fit model parameters. |
| Validation set | Examples used to choose model settings. |
| Test set | Unseen examples used for the final estimate. |
| Parameter | Learned from data, such as a regression weight. |
| Hyperparameter | Chosen before training, such as tree depth or `k`. |
| Overfitting | Excellent training results with weak unseen results. |
| Underfitting | A model too simple to capture the useful pattern. |

## Learning types

**Supervised learning** uses labelled examples. Regression predicts numbers and classification predicts categories.

**Unsupervised learning** has no target label. Clustering groups similar rows and dimensionality reduction compresses features while retaining structure.

<!-- index -->
**0 / 21 notebooks** · 9 algorithms · 11 concepts · 1 capstone

Next study · Linear regression

### Explore by folder

- [Supervised](Supervised/)
- [Unsupervised](Unsupervised/)
<!-- index -->

## 21-day traditional ML roadmap

| Day | Study |
| ---: | --- |
| 01 | Linear Regression · supervised regression |
| 02 | Logistic Regression · supervised classification |
| 03 | K-Nearest Neighbors · supervised classification |
| 04 | Decision Tree · supervised learning |
| 05 | Random Forest · supervised learning |
| 06 | Naive Bayes · supervised classification |
| 07 | Support Vector Machine · supervised learning |
| 08 | K-Means · unsupervised clustering |
| 09 | Principal Component Analysis · unsupervised dimensionality reduction |
| 10 | Data collection, dataset documentation and problem framing · concept |
| 11 | Exploratory data analysis and visualisation · concept |
| 12 | Missing values, outliers and categorical encoding · concept |
| 13 | Scaling, transformations and preprocessing pipelines · concept |
| 14 | Feature engineering and feature selection · concept |
| 15 | Train, validation and test splits · concept |
| 16 | Cross-validation and reliable evaluation metrics · concept |
| 17 | Hyperparameter tuning and model selection · concept |
| 18 | Imbalanced data, thresholds and error analysis · concept |
| 19 | Explainability, fairness, reproducibility and model limits · concept |
| 20 | End-to-end ML project design and deployment checklist · concept |
| 21 | Capstone · identify and solve a real-world problem using the complete workflow |

The capstone must define a real-world problem, justify the dataset, compare suitable baseline and traditional models, prevent leakage, tune on validation data, evaluate on held-out data, explain errors, document limitations and present an actionable conclusion. Compare scores within a study. Different datasets, units and test splits make cross-study rankings misleading.
