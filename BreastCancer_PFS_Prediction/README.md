\# Breast Cancer Progression-Free Survival (PFS) Prediction



\## Project Overview



This project focuses on predicting progression-free survival (PFS) among breast cancer patients using clinical and observational data from the Novartis Breast Cancer PFS Prediction Kaggle competition.



The objective is to develop statistical and machine-learning models that estimate patient progression risk using information available within the first 99 days.



\## Objectives



\- Understand and assess the quality of clinical datasets.

\- Explore patient characteristics and progression outcomes.

\- Apply survival analysis methods.

\- Engineer meaningful patient-level features.

\- Develop and compare machine-learning models.

\- Evaluate models using concordance-based survival metrics.

\- Generate predictions for the Kaggle competition.



\## Project Structure



```text

BreastCancer\_PFS\_Prediction/

├── data/

│   ├── raw/

│   └── processed/

├── notebooks/

├── src/

│   ├── preprocessing.py

│   ├── survival\_models.py

│   ├── machine\_learning.py

│   └── evaluation.py

├── results/

│   ├── figures/

│   └── models/

├── breast\_cancer\_pfs\_prediction.py

└── README.md

```



\## Technologies



\- Python

\- Pandas and NumPy

\- Matplotlib and Seaborn

\- Scikit-learn

\- Survival analysis libraries

\- Jupyter Notebook



\## Methodology



1\. Data understanding

2\. Exploratory data analysis

3\. Survival analysis

4\. Feature engineering

5\. Machine learning

6\. Model evaluation

7\. Kaggle submission



\## Important Considerations



\- Preserve original raw datasets.

\- Avoid information leakage.

\- Use only information available within the first 99 days.

\- Aggregate repeated patient observations before joining supplementary datasets.

\- Respect differences between observational and interventional study populations.

\- Higher prediction scores must indicate higher progression risk.



\## Competition



Novartis Breast Cancer PFS Prediction — Kaggle.



