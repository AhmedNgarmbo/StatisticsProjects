import pandas as pd


def load_main_data(data_dir):
    """Load the main training and test datasets."""
    train = pd.read_csv(data_dir / "train.csv")
    test = pd.read_csv(data_dir / "test.csv")

    return train, test


def check_missing_values(data):
    """Calculate missing values in each column."""
    missing = data.isnull().sum()

    summary = pd.DataFrame({
        "Missing_Count": missing,
        "Missing_Percent": (missing / len(data)) * 100
    })

    return summary.sort_values(
        "Missing_Percent",
        ascending=False
    )