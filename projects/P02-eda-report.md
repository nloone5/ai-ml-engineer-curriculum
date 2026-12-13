# P02 · Exploratory Data Analysis Report

**Modules:** 02–03 · **When:** Weeks 5–6 (Jan 11 – Jan 24) · **Time:** ~10 hrs

## Pitch
A polished, question-driven analysis of a real, messy dataset, published as a notebook + a short written report. You'll reuse this dataset to build the P03 model.

## Dataset (pick one; must be big enough to be messy, ≥ 50k rows)
- **Recommended: used vehicle listings** (several large ones on Kaggle, e.g. Craigslist used cars). Great for P03 price prediction.
- Alternative: equipment/trailer auction results if you can find a public source (ties to your industry)
- Alternative: ERCOT (Texas grid) load data: time series flavor
- Alternative: NYC taxi trips (Parquet, huge, good for Polars/DuckDB practice)

## Requirements
1. **Write 5 questions first**, e.g. "How does price depreciate with age, by make?", "Which features most correlate with price?", "Are there regional price differences in Texas vs elsewhere?"
2. **Load + profile:** dtypes, missingness per column, duplicates, cardinality, outliers
3. **Clean** with a reproducible function/pipeline (not ad-hoc cell edits): fix types, handle impossible values (price = $1, year = 1900), decide on missing values, and *document every decision*
4. **Analyze** using pandas *and* at least one Polars or DuckDB SQL section (window functions)
5. **Visualize:** ≥ 8 clear charts, each with a title that states the finding ("Prices drop ~15%/year for the first 5 years"), not just the variable names
6. **Stats:** at least one confidence interval or hypothesis test answering a question (e.g. are prices really different between two regions?)
7. **Output:** a cleaned Parquet file + a `report.md` (1–2 pages: questions, findings, caveats, next steps for modeling)

## Done when
- [ ] The notebook runs top-to-bottom from raw data (`Restart & Run All`)
- [ ] Cleaned Parquet saved with a data dictionary
- [ ] report.md written for a non-technical reader
- [ ] Repo public with a README showing 2–3 of the best charts

## Resume bullet template
"Analyzed 400k+ vehicle listings with pandas/Polars/DuckDB; built a reproducible cleaning pipeline and identified the key price drivers later used for modeling."
