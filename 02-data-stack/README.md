# 02 · The Data Stack (Weeks 4–6 · Jan 4 – Jan 24)

Every ML and AI job touches data: cleaning eval sets, analyzing logs of LLM calls, building training sets, debugging why retrieval fails on certain document types. This module makes you fast and fluent with the standard tools.

## Objectives
- Think in **vectorized operations** (NumPy), not Python loops
- Clean, reshape, join and aggregate tabular data quickly (pandas, Polars)
- Make clear plots that answer a question
- Write analytical SQL (CTEs, window functions) comfortably

## Topics

### NumPy (Week 4)
- [ ] `ndarray`: shape, dtype, strides (conceptually), views vs copies
- [ ] Creation: `arange`, `linspace`, `zeros`, random `Generator` (`np.random.default_rng`)
- [ ] Indexing: slicing, boolean masks, fancy indexing, `np.where`
- [ ] **Broadcasting rules** (the #1 concept; PyTorch uses identical rules)
- [ ] Reductions with `axis=`, `keepdims=`
- [ ] Linear algebra: `@`, `.T`, `np.linalg.norm`, `solve`, `inv` (and why you rarely use `inv`)
- [ ] Vectorizing a loop; timing it with `%timeit`

### pandas & Polars (Weeks 4–5)
- [ ] Series/DataFrame, dtypes (incl. `category`, nullable ints, datetimes)
- [ ] Reading CSV/Parquet/JSON; why Parquet beats CSV
- [ ] Selection: `.loc`, `.iloc`, boolean filtering, `.query`
- [ ] Missing data: `isna`, `fillna`, `dropna`, and *deciding* what to do
- [ ] `groupby` + `agg`, `transform`, `pivot_table`, `melt`, `merge` (join types!)
- [ ] Time series: `to_datetime`, `resample`, rolling windows
- [ ] Method chaining with `.assign()` and `.pipe()`; avoid `SettingWithCopyWarning`
- [ ] **Polars:** expressions, `select`/`with_columns`/`filter`/`group_by`, lazy mode (`scan_parquet` → `collect`). Polars is increasingly common in new codebases and much faster on big data.

### Visualization (Week 5)
- [ ] matplotlib's object API (`fig, ax = plt.subplots()`)
- [ ] seaborn for statistical plots: `histplot`, `boxplot`, `scatterplot`, `heatmap`, `pairplot`
- [ ] Plot choice: distribution → histogram/box; relationship → scatter; trend → line; comparison → bar
- [ ] Optional: plotly for interactive charts

### SQL (Week 5)
- [ ] SELECT/WHERE/GROUP BY/HAVING/ORDER BY, all JOIN types
- [ ] CTEs (`WITH`), subqueries
- [ ] **Window functions:** `ROW_NUMBER`, `RANK`, `LAG/LEAD`, running totals with `SUM() OVER (...)`
- [ ] Use **DuckDB** from Python to run SQL directly on Parquet/CSV/pandas DataFrames
- [ ] You know Postgres via Prisma; now write raw SQL against it (you'll use pgvector in module 04)

## Resources
- **Primary:** *Python for Data Analysis* 3rd ed. (free online): ch. 4 (NumPy), 5–8 (pandas), 9 (plotting), 10 (groupby), 11 (time series)
- **NumPy drills:** `numpy-100` exercises 1–50
- **Polars:** user guide "Getting started" + "Expressions"
- **SQL:** Kaggle *Intro to SQL* + *Advanced SQL*; DuckDB docs "SQL introduction"
- Optional: *From Python to NumPy* (Rougier) for deep vectorization intuition

## Exercises
1. **numpy-100** problems 1–50 (do them in a notebook; aim for one-liners).
2. **Linear regression from scratch in NumPy** (bridge to module 03):
   - Generate `X` (n=500, 3 features) and `y = X @ w_true + b + noise`
   - Implement MSE loss and its gradient w.r.t. `w` and `b` (vectorized, no loops over samples)
   - Run gradient descent; plot loss vs iteration; compare learned `w` to `w_true` and to the closed-form `np.linalg.lstsq` solution
3. **pandas vs Polars:** take a 1M+ row dataset (e.g. NYC taxi trips Parquet) and compute the same 3 aggregations in both. Time them.
4. **SQL window functions:** on the same data in DuckDB: top 3 days per month by revenue, 7-day rolling average, month-over-month % change.

## Project
**P02 · EDA Report** (`../projects/P02-eda-report.md`): a polished exploratory analysis that becomes the dataset for P03.

## Checkpoint
- [ ] You can predict the output shape of a broadcast operation before running it
- [ ] You can do any groupby/merge/pivot task without Googling the syntax for most of it
- [ ] You can write a window-function query from scratch
- [ ] Your NumPy linear regression matches `lstsq` to ~3 decimal places
