def prepare_survival_data(data):
    """
    Prepare the time-to-event and event indicator variables.
    """
    required_columns = ["PROGRESSDAY", "PROGRESS"]

    missing = [
        col for col in required_columns
        if col not in data.columns
    ]

    if missing:
        raise ValueError(f"Missing required columns: {missing}")

    return data[required_columns].copy()