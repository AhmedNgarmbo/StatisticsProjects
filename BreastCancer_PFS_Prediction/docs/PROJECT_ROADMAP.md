\# Novartis Breast Cancer PFS Prediction

\## Statistical Research and Machine Learning Project Roadmap



\## 1. Project Vision



This project aims to develop statistically rigorous and competitive machine-learning models to predict progression-free survival (PFS) among breast cancer patients using clinical and observational data from the Novartis Breast Cancer PFS Prediction competition.



The objective is to estimate patient progression risk using information available within the first 99 days of treatment and follow-up.



This project will be approached as a serious statistical research and machine-learning study, rather than simply a Kaggle exercise.



A central challenge is developing models that perform well across different clinical study settings, particularly observational registries and interventional clinical trials.



\## 2. Research Objectives



Our priorities are to:



1\. Understand the clinical datasets, variables, and survival outcomes.

2\. Assess data quality, missingness, and structural differences.

3\. Develop statistically sound survival-analysis baselines.

4\. Engineer meaningful patient-level predictive features.

5\. Develop and compare advanced survival machine-learning models.

6\. Optimize the official Domain-Stratified Harrell's Concordance Index.

7\. Interpret important predictive variables and model behavior.

8\. Produce a reproducible, competition-ready Kaggle submission.



\## 3. Overall Project Architecture



The project will follow a 10-stage workflow, progressing from data understanding to final model deployment.



\### Stage 1 — Data Acquisition and Understanding



\*\*Objective:\*\* Understand the complete structure and meaning of the available data.



Activities:

\- Inspect training, test, and supplementary datasets.

\- Review the official competition data dictionary.

\- Identify patient identifiers and outcome variables.

\- Understand `PROGRESS` and `PROGRESSDAY`.

\- Examine the distribution of `STUDYTYPE`.

\- Understand the structure of repeated patient observations.

\- Document the available variables and their clinical meanings.



Expected output:

\- Dataset inventory.

\- Data dictionary.

\- Initial data understanding report.



\### Stage 2 — Data Quality Assessment



\*\*Objective:\*\* Identify data-quality problems before statistical modeling.



Activities:

\- Examine missing values and missingness patterns.

\- Identify duplicate records and inconsistent identifiers.

\- Inspect variable types and category definitions.

\- Examine outliers and unusual values.

\- Investigate structural missingness.

\- Compare data completeness across study types.

\- Examine the supplementary longitudinal datasets.



Important consideration:



Missing values must not automatically be replaced with zero. Some missing values represent unavailable information, while others are structurally missing or associated with specific clinical conditions.



Expected output:

\- Missingness report.

\- Data-quality summary.

\- Documented data-cleaning decisions.



\### Stage 3 — Exploratory Data Analysis (EDA)



\*\*Objective:\*\* Understand patient characteristics, clinical variables, and progression outcomes.



Activities:

\- Analyze patient demographics and baseline characteristics.

\- Examine cancer stage, tumor characteristics, and treatment history.

\- Explore adverse events and concomitant medications.

\- Investigate vital signs, ECG measurements, and quality-of-life variables.

\- Examine progression events and censoring times.

\- Compare distributions across available study types.

\- Investigate associations between candidate predictors and outcomes.



Expected output:

\- Descriptive statistics.

\- Visualizations and distribution plots

