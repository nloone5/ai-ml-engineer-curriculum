# 06 · Classical Machine Learning (Weeks 13–14 · Mar 8 – Mar 21)

Most production ML in companies is still tabular: pricing, churn, fraud, forecasting, ranking. Gradient-boosted trees remain hard to beat on tabular data. Even LLM-focused interviews test these fundamentals, and a lot of "AI" work (classifiers for routing, evaluating, filtering) uses them.

## Objectives
- Run a full supervised ML project with scikit-learn: split → preprocess → baseline → model → validate → tune → interpret
- Know the main algorithms well enough to explain how they work and when to use them
- Avoid the classic mistakes: leakage, wrong metric, tuning on the test set

## Topics

### Week 13: The scikit-learn way
- [ ] Estimator API: `fit`, `predict`, `predict_proba`, `transform`, `score`
- [ ] `Pipeline` + `ColumnTransformer` (scaling, one-hot encoding, imputation) so preprocessing is fit only on training data
- [ ] `train_test_split` (stratified), `cross_val_score`, `KFold`/`StratifiedKFold`, `TimeSeriesSplit`
- [ ] **Data leakage:** target leakage, train/test contamination, time leakage
- [ ] Linear regression, Ridge/Lasso (regularization), logistic regression
- [ ] k-nearest neighbors (and its link to vector search)
- [ ] Decision trees (splits, depth, overfitting), random forests (bagging)
- [ ] Unsupervised: k-means, PCA, and clustering embeddings (e.g. topic-cluster your F1 documents)

### Week 14: Getting good results
- [ ] **Gradient boosting:** how boosting works; XGBoost / LightGBM / CatBoost; key hyperparameters (learning rate, n_estimators, max_depth, early stopping)
- [ ] Feature engineering: dates, ratios, target encoding (carefully), text features (TF-IDF), embeddings as features
- [ ] Hyperparameter tuning: grid vs random vs Bayesian (**Optuna**)
- [ ] Imbalanced classes: class weights, resampling, threshold tuning, PR-AUC
- [ ] Probability calibration
- [ ] Interpretability: permutation importance, **SHAP**
- [ ] Model persistence (`joblib`/`skops`), serving behind FastAPI

## Resources
- **Primary:** Géron, *Hands-On ML with Scikit-Learn and PyTorch*, chapters 2–9 (ch. 2 is a complete end-to-end project; do it fully)
- scikit-learn User Guide: "Pipelines and composite estimators", "Cross-validation", "Model evaluation"
- StatQuest videos: decision trees, random forests, gradient boost (parts 1–4), XGBoost
- Kaggle Learn: Intermediate ML, Feature Engineering
- Optional: ISLP (free) chapters 2–8 for more theory

## Exercises
1. Géron ch. 2 end-to-end project, **typed out** (not copy-pasted).
2. Implement k-NN and a decision stump from scratch in NumPy; compare with scikit-learn.
3. On a classification dataset with ~5% positives: show how accuracy misleads, then optimize the threshold for F1.
4. Cluster your F1 corpus's chunk embeddings with k-means; label clusters with an LLM; plot with PCA/UMAP.

## Project
**P03 · Price Predictor** (`../projects/P03-price-predictor.md`): uses the P02 dataset.

## Checkpoint
- [ ] You can explain bagging vs boosting and why boosted trees dominate tabular data
- [ ] You can name 3 forms of leakage and how pipelines prevent one of them
- [ ] You can choose a metric for a business problem and defend it
- [ ] P03 beats a naive baseline by a meaningful, cross-validated margin
