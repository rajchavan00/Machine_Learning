# Supervised learning

A labelled example pairs features $x$ with a known answer $y$. Fit on training examples, choose settings on validation data and measure the final model once on unseen test data.

## 01 · Linear regression

Predict a number with a weighted sum $\hat y=b+w^Tx$. The intercept $b$ is the starting value and each weight in $w$ measures the change per unit of its feature, holding others fixed. Least squares minimizes the average squared error over $n$ examples.

$$
L=\frac{1}{n}\sum_i(y_i-\hat y_i)^2
$$

A delivery estimate of $5+2x$ minutes gives 11 minutes for 3 km. If the trip takes 13 minutes, its squared error is 4.

## 02 · Logistic regression

Turn a score $z=b+w^Tx$ into a probability using the sigmoid.

$$
p=\frac{1}{1+e^{-z}}
$$

At $z=0$ the probability is 0.5. At $z=\ln 3$ it is 0.75. Training minimizes log loss, so a confident wrong prediction costs more than an uncertain one.

## 03 · K-nearest neighbors

Measure distance to each training point $a$ across features $j$.

$$
d(x,a)=\sqrt{\sum_j(x_j-a_j)^2}
$$

A difference of 3 and 4 on two axes gives distance 5. If two of the three closest points are blue, an unweighted vote predicts blue. Scale features first so large units do not dominate.

## 04 · Decision tree

Ask a sequence of questions. A classification tree can choose the split that most reduces weighted Gini impurity, where $p_c$ is the fraction of examples in class $c$.

$$
G=1-\sum_c p_c^2
$$

A half-red, half-blue node has impurity 0.5. A fully blue node has impurity 0. Limit depth to reduce memorization.

## 05 · Random forest

Train trees on resampled rows and consider random subsets of features at splits. Averaging reduces the influence of errors unique to one tree. For $T$ trees with class probabilities $p_t$ the forest estimates

$$
p(c|x)=\frac{1}{T}\sum_{t=1}^T p_t(c|x)
$$

Estimates of 0.6, 0.7 and 0.8 give a mean of 0.7. Highly correlated trees offer less benefit.

## 06 · Naive Bayes

Start with a class frequency and multiply by how likely each feature is within that class. The simplifying assumption is conditional independence given the class.

$$
P(c|x)\propto P(c)\prod_j P(x_j|c)
$$

With equally frequent classes, a word appearing in 80% of spam and 20% of ordinary mail gives scores 0.4 and 0.1. Normalizing yields 80% spam probability for that single clue.

## 07 · Support vector machine

A linear classifier predicts the sign of $f(x)=w^Tx+b$. The points closest to the boundary help determine its position. For labels $y$ of +1 or −1, hinge loss penalizes points inside the margin.

$$
L=\max(0,1-yf(x))
$$

For a positive example scored 0.4, loss is 0.6. At 1.2 it is zero. The parameter C balances the penalty for violations against a wider margin.
