# P03 · Price Predictor: End-to-End Classical ML

**Module:** 06 · **When:** Weeks 13–14 (Mar 8 – Mar 21) · **Time:** ~15 hrs

## Pitch
Predict a listing's price from its attributes, with honest validation, an explanation for every prediction, and a live API.

## Data
The cleaned Parquet from P02 (or another tabular regression dataset with ≥ 50k rows).

## Requirements
1. **Problem framing** in the README: target, metric (MAE in dollars is most interpretable; also RMSE, R²; consider predicting log-price), and the business use
2. **Split** properly: hold out a test set once; use cross-validation on the rest. If listings have dates, consider a time-based split and explain why
3. **Baselines:** median price; median by make/model; linear regression
4. **Pipeline:** `ColumnTransformer` (impute, scale, one-hot/target-encode) + model in one `Pipeline`, so there's no leakage
5. **Models:** Ridge, random forest, **LightGBM or XGBoost** with early stopping
6. **Tuning:** Optuna (≥ 50 trials) on the boosted model, CV inside the objective
7. **Error analysis:** where is the model worst (by make, price band, age)? Plot residuals
8. **Interpretability:** SHAP summary plot + per-prediction explanation
9. **Serving:** FastAPI `POST /predict` returning price + top 3 SHAP reasons; pydantic request schema; Dockerfile
10. **Tests:** schema validation, model loads, prediction in a sane range

## Stretch
- Prediction intervals (quantile regression with LightGBM) → "price range" instead of a single number
- A tiny SvelteKit form calling the API
- Add text features from the listing description (TF-IDF or embeddings) and measure the lift

## Done when
- [ ] Results table: baselines vs models (CV mean ± std, and final test score once)
- [ ] API runs in Docker; README with SHAP plot and example request

## Resume bullet template
"Built a vehicle price model (LightGBM, Optuna, SHAP) reducing MAE by X% over a make/model baseline; served with per-prediction explanations via FastAPI + Docker."
