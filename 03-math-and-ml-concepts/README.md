# 03 · Math & ML Concepts (Weeks 4–6, alongside module 02)

You don't need a math degree. You need **working intuition** for a small set of ideas that show up constantly: vectors and dot products (embeddings, attention), derivatives and the chain rule (backprop), and probability (sampling, evaluation, uncertainty). Plus the core ML vocabulary every interviewer assumes.

Budget: ~4–5 hours/week for three weeks. Watch, then *code* each idea in NumPy.

## Part 1: Linear algebra (Week 4)
**Watch:** 3Blue1Brown *Essence of Linear Algebra*, episodes 1–9 + 14 (~2.5 hrs).

- [ ] Vectors as points/arrows and as lists of features
- [ ] Dot product = similarity (it's literally what cosine similarity and attention scores are)
- [ ] Matrices as linear transformations; matrix–vector and matrix–matrix multiplication
- [ ] Shapes: `(n, d) @ (d, k) → (n, k)`; this is what a neural network layer does
- [ ] Transpose, identity, inverse (conceptually)
- [ ] Norms (L1, L2), unit vectors, normalization
- [ ] Intuition only: eigenvectors, rank, and that PCA finds the directions of most variance

**Code it:** implement cosine similarity, a dense layer (`X @ W + b`), and a projection to 2D with PCA via `np.linalg.svd`.

## Part 2: Calculus (Week 5)
**Watch:** 3Blue1Brown *Essence of Calculus* episodes 1–4, then *Neural Networks* chapters 1–4 (~2.5 hrs).

- [ ] Derivative = rate of change = slope
- [ ] Partial derivatives and the gradient (vector of partials, pointing uphill)
- [ ] **The chain rule** (the entire basis of backpropagation)
- [ ] Gradient descent: step opposite the gradient; learning rate too big/small
- [ ] Common derivatives you'll see: x², eˣ, log x, sigmoid, ReLU

**Code it:** numerical gradient checking: compare your analytical gradient from the module 02 linear regression with `(f(x+h) - f(x-h)) / 2h`.

## Part 3: Probability & statistics (Week 5)
**Watch:** StatQuest videos on: histograms/distributions, normal distribution, mean/variance/std, p-values, hypothesis testing, Bayes' theorem, maximum likelihood (~3 hrs total).

- [ ] Random variables, distributions (Bernoulli, binomial, normal, uniform, categorical)
- [ ] Expectation, variance, standard deviation
- [ ] Conditional probability and **Bayes' theorem**
- [ ] Softmax turns scores into a probability distribution; temperature reshapes it (this is LLM sampling)
- [ ] Log-probabilities and why we use them; cross-entropy loss = negative log-likelihood
- [ ] Sampling, sample size, confidence intervals, standard error
- [ ] Hypothesis tests and p-values, at the level of "is my new prompt *actually* better or is it noise?"
- [ ] Correlation ≠ causation; Simpson's paradox

**Code it:** implement softmax with temperature in NumPy and plot the distribution at T = 0.2, 1, 2. Then bootstrap a 95% confidence interval for an accuracy score.

## Part 4: ML concepts crash course (Week 6)
**Do:** Google *Machine Learning Crash Course* (free), modules on ML models (linear/logistic regression), data (numerical/categorical, datasets, generalization, overfitting). Supplement with StatQuest on bias/variance, cross-validation, ROC/AUC, regularization.

- [ ] Supervised vs unsupervised vs self-supervised (how LLMs are pretrained) vs reinforcement learning
- [ ] Regression vs classification; features, labels, examples
- [ ] Loss functions: MSE, MAE, cross-entropy
- [ ] Gradient descent, SGD, mini-batches, epochs, learning rate
- [ ] Train / validation / test splits, and **data leakage**
- [ ] **Overfitting vs underfitting; bias–variance trade-off**
- [ ] Regularization: L1/L2, dropout, early stopping
- [ ] Cross-validation
- [ ] Classification metrics: accuracy, precision, recall, F1, confusion matrix, ROC-AUC, PR-AUC, and when accuracy lies (class imbalance)
- [ ] Regression metrics: MAE, RMSE, R²
- [ ] Baselines: always compare to a dumb baseline first

## Checkpoint
Explain each of these **out loud in under 90 seconds**, as if to a senior engineer who isn't in ML:
- [ ] Why is cosine similarity used for embeddings?
- [ ] What does gradient descent do, and what happens if the learning rate is too high?
- [ ] How does backprop use the chain rule?
- [ ] What's overfitting, how do you detect it, and three ways to fix it?
- [ ] Precision vs recall: give a case where you'd optimize each
- [ ] What does temperature do when sampling from an LLM?
- [ ] Your eval accuracy went from 82% to 85% on 100 examples. Is that a real improvement?
