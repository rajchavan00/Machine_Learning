# Algorithm Reference

This is the theory and implementation companion for the notebooks. The formulas use `x` for one input vector, `y` for the answer, `w` for learned weights and `b` for an intercept. The scikit-learn estimator API follows the same pattern: `fit(X_train, y_train)`, `predict(X_test)` and, when available, `predict_proba(X_test)`.

## 1. Linear Regression

**Use it for** a continuous number such as price, time or demand. It assumes the expected target can be approximated by a weighted sum.

$$\hat y=b+w^Tx$$

The ordinary least-squares objective is $\mathrm{MSE}=\frac1n\sum_i(y_i-\hat y_i)^2$. The gradient for a weight is $\frac{\partial L}{\partial w_j}=-\frac2n\sum_i x_{ij}(y_i-\hat y_i)$. A house with $x=[1000,2]$, $w=[120,5000]$ and $b=20000$ has prediction $150000$. Use MAE for an easy-to-read average error, RMSE for errors in target units with extra penalty for large misses, and $R^2=1-SS_{res}/SS_{tot}$ for variance explained.

```python
from sklearn.linear_model import LinearRegression
model = LinearRegression().fit(X_train, y_train)
predictions = model.predict(X_test)
```

## 2. Logistic Regression

**Use it for** binary classification. First calculate $z=b+w^Tx$, then convert it to a probability with $\sigma(z)=1/(1+e^{-z})$. For label $y\in\{0,1\}$, log loss is $-[y\log p+(1-y)\log(1-p)]$.

If $z=0$, $p=0.5$. If $z=\ln 3$, $p=0.75$. A threshold such as 0.5 turns probability into a class, while the threshold can be moved when false negatives cost more. Report precision $TP/(TP+FP)$, recall $TP/(TP+FN)$, F1 and a confusion matrix.

```python
from sklearn.linear_model import LogisticRegression
model = LogisticRegression(max_iter=1000).fit(X_train, y_train)
probabilities = model.predict_proba(X_test)[:, 1]
```

## 3. K-Nearest Neighbors

**Use it for** prediction by similarity. Euclidean distance is $d(a,x)=\sqrt{\sum_j(a_j-x_j)^2}$. The classifier votes among the nearest `k` rows. The regressor averages their targets. Scaling matters because a feature measured in thousands can otherwise dominate distance.

For points differing by 3 and 4, distance is 5. Small `k` follows local noise, large `k` smooths the boundary. Choose `k` with validation.

```python
from sklearn.neighbors import KNeighborsClassifier
model = KNeighborsClassifier(n_neighbors=5).fit(X_train, y_train)
```

## 4. Decision Tree

**Use it for** interpretable rules. A classification split can minimize weighted Gini impurity $G=1-\sum_c p_c^2$, where $p_c$ is a class fraction. Entropy uses $H=-\sum_c p_c\log_2p_c$. Regression trees minimize squared error within each leaf.

A node containing half red and half blue has $G=0.5$. A pure node has $G=0$. Limit `max_depth`, `min_samples_leaf` or prune to control overfitting.

```python
from sklearn.tree import DecisionTreeClassifier
model = DecisionTreeClassifier(max_depth=4, random_state=42).fit(X_train, y_train)
```

## 5. Random Forest

**Use it for** a strong general-purpose baseline. It averages many trees trained on bootstrap samples and random feature subsets. For `T` trees, $\hat p(c|x)=\frac1T\sum_t p_t(c|x)$. Averaging reduces variance when trees make partly independent errors.

```python
from sklearn.ensemble import RandomForestClassifier
model = RandomForestClassifier(n_estimators=200, random_state=42, n_jobs=-1).fit(X_train, y_train)
```

## 6. Naive Bayes

**Use it for** fast classification, especially text or small datasets. Bayes' rule is $P(c|x)=P(x|c)P(c)/P(x)$. The naive assumption is $P(x|c)=\prod_jP(x_j|c)$. With a 0.5 class prior and likelihoods 0.8 and 0.6, the unnormalised score is 0.24. Compare it with the other class score and normalise.

```python
from sklearn.naive_bayes import GaussianNB
model = GaussianNB().fit(X_train, y_train)
```

## 7. Support Vector Machine

**Use it for** a margin-based classifier or regressor. A linear boundary is $f(x)=w^Tx+b$. Hinge loss is $\max(0,1-yf(x))$ for $y\in\{-1,+1\}$. A positive row scored 0.4 has loss 0.6; a row scored 1.2 has loss 0. The `C` parameter controls the penalty for margin violations. Scale features before using an RBF kernel.

```python
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.svm import SVC
model = make_pipeline(StandardScaler(), SVC(probability=True, random_state=42)).fit(X_train, y_train)
```

## 8. K-Means

**Use it for** grouping unlabelled rows. Each row is assigned to its closest centroid and each centroid becomes the mean of its assigned rows. It minimises inertia $J=\sum_i\lVert x_i-\mu_{c_i}\rVert^2$. Points 2 and 4 have mean 3 and total squared distance 2.

```python
from sklearn.cluster import KMeans
model = KMeans(n_clusters=3, n_init=20, random_state=42).fit(X_scaled)
labels = model.labels_
```

Choose the number of clusters with an elbow plot and silhouette score. Standardise features and check stability across seeds.

## 9. Principal Component Analysis

**Use it for** visualisation, compression and noise reduction. After centering $X$, PCA finds unit direction $v$ maximising $v^T\frac{X^TX}{n-1}v$. Directions are covariance eigenvectors. If eigenvalues are 9 and 1, the first component explains 90% of variance.

```python
from sklearn.decomposition import PCA
model = PCA(n_components=2).fit(X_train_scaled)
X_2d = model.transform(X_test_scaled)
```

Fit PCA only on training data. High variance is not automatically predictive.

## How to write a new notebook

Every notebook should contain the question, source and version, assumptions, data dictionary, exploratory plots, a baseline, a train/test split, preprocessing in a pipeline, the model formula, hyperparameter choices, test metrics, error analysis, limitations and a plain-language conclusion. Finish with a computed line such as `RESULT: RMSE 12.34` so the repository index can verify that the notebook actually ran.
