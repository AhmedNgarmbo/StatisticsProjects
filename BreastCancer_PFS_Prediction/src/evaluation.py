def check_predictions(predictions):
    """
    Check whether predictions contain valid numeric values.
    """
    import numpy as np

    predictions = np.asarray(predictions)

    if not np.issubdtype(predictions.dtype, np.number):
        raise ValueError("Predictions must be numeric.")

    if not np.isfinite(predictions).all():
        raise ValueError("Predictions contain missing or infinite values.")

    return True