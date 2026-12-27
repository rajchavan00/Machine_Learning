# Unsupervised learning

Here the model works from features alone. Check whether the pattern survives different samples and scaling choices.

## 08 · K-means

Assign each point to its nearest center and move each center to the mean of its assigned points. Repeat to reduce the total squared distance, also called inertia.

$$
J=\sum_{i=1}^n \lVert x_i-\mu_{c_i}\rVert^2
$$

Here $c_i$ identifies the cluster of point $x_i$ and $\mu$ is its center. Values 2 and 4 share a center at 3 and contribute 2 to inertia. More clusters can lower inertia automatically, so also check separation and stability.

## 09 · Principal component analysis

PCA finds directions that capture variation. Center the data matrix $X$ by subtracting each column mean. The first unit vector $v$ maximizes projected variance.

$$
\max_{\lVert v\rVert=1} v^T\frac{X^TX}{n-1}v
$$

The next directions are perpendicular to earlier ones. With covariance eigenvalues 9 and 1, the first component retains 9 out of 10 units of variance, or 90%. High variance does not guarantee predictive power.
