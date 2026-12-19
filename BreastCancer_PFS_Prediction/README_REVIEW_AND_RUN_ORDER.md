# Novartis Breast Cancer PFS — Revised Project Notebooks

## Important limitation of this review
Only eight Jupyter notebooks were uploaded. The raw `train.csv`, `test.csv`, `sample_submission.csv`, supplementary CSV files, data dictionary, and generated audit CSVs were not uploaded. Therefore, this package revises the notebook logic but does not directly clean or revalidate the underlying patient-level CSV data. Run the revised notebooks against the original local project data.

## Recommended execution order
1. `01_data_understanding_REVISED.ipynb`
2. `02_exploratory_analysis_REVISED.ipynb`
3. `03_survival_analysis_REVISED.ipynb`
4. `04_feature_engineering_REVISED.ipynb`
5. `05_feature_quality_and_leakage_audit_REVISED.ipynb`
6. `06_model_development_and_validation_REVISED.ipynb`
7. `07_temporal_feature_provenance_review.ipynb`
8. `08_advanced_survival_models.ipynb`
9. `09_final_model_evaluation_and_submission_audit.ipynb`

## Critical corrections made
- Replaced hard-coded Windows project paths with a portable project-root rule.
- Replaced the empty survival-analysis notebook with Kaplan–Meier and Day-99 checks.
- Corrected the audit policy: the six-row local test is a placeholder, so test-only missingness must not be used to exclude predictors.
- Duplicate and constant-feature exclusions are now derived from labeled training data only.
- Added a conservative holdout for unverified main-table adverse-event/medical-history/treatment feature families until their Day-99 timing is confirmed.
- Updated the Cox settings to the convergent ridge setup used in the successful run (`penalizer=0.5`, `l1_ratio=0.0`, maximum 100 steps).
- Kept the official risk direction: larger prediction means higher risk / earlier progression.
- Added a repeated five-fold comparison of Cox, Random Survival Forest, and Gradient Boosting Survival Analysis (the latter two require `scikit-survival`).
- Added temporal provenance and final submission audit notebooks.
- Cleared stored notebook outputs so old results are not mistaken for results from revised code.

## Important modeling facts
- The supplied labeled training set has only `STUDYTYPE=2`; Study Type 1 performance cannot be directly validated.
- The six-row test file is a schema placeholder; hidden Kaggle scoring uses a larger cohort. Never hardcode the six local IDs.
- The current 0.616 Cox holdout score is a Study Type 2-only single-split estimate, not the full competition score.
- A successful notebook run does not prove every main-table feature is temporally safe.
- The revised modeling notebook holds out unverified main-table fields such as `STAGEINITDAY`, `SAECOUNT`, `CTCCOUNT`, `MHCOUNT`, `CMCOUNT`, and relevant SAE/CTCAE/MH/CMATC feature families. Reintroduce only after source timing is verified.

## Data cleaning
The uploaded package does not include raw CSV data, so no raw dataset was directly modified. Revised Notebook 04 removes exact duplicate rows from in-memory supplementary-table copies, reports the number removed, preserves conflicting patient-day records for review/aggregation, and leaves original raw files unchanged.

## Required environment
Core: Python, pandas, numpy, matplotlib, scikit-learn, lifelines, nbformat.
Optional advanced survival models: scikit-survival.
Run the optional model notebook only after confirming the optional package is installed in the target environment.
