from pathlib import Path

import pandas as pd

# Project directories
PROJECT_DIR = Path(__file__).resolve().parent
DATA_DIR = PROJECT_DIR / "data" / "raw"
RESULTS_DIR = PROJECT_DIR / "results"

# Create results directories if needed
RESULTS_DIR.mkdir(parents=True, exist_ok=True)

# Load main datasets
train = pd.read_csv(DATA_DIR / "train.csv")
test = pd.read_csv(DATA_DIR / "test.csv")

if __name__ == "__main__":
    print("Breast Cancer PFS Prediction Project")
    print("-----------------------------------")
    print(f"Training data: {train.shape}")
    print(f"Test data: {test.shape}")
    print(f"Training patients: {train['USUBJID'].nunique()}")
    print(f"Test patients: {test['USUBJID'].nunique()}")