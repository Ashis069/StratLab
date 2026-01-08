import pandas as pd
import numpy as np



def compute_rolling_volatility(
    df: pd.DataFrame,
    return_col: str = "daily_return",
    window: int = 7,
    column_name: str | None = None
) -> pd.DataFrame:
    """
    Computes rolling volatility (standard deviation) of returns.

    Parameters
    ----------
    df : pd.DataFrame
        DataFrame containing returns column (daily_return or log_return)
    return_col : str
        Name of the returns column
    window : int
        Rolling window size
    column_name : str, optional
        Output column name

    Returns
    -------
    pd.DataFrame
        DataFrame with an additional rolling volatility column
    """

    if return_col not in df.columns:
        raise ValueError(f"Input DataFrame must contain '{return_col}' column")

    if not isinstance(window, int) or window <= 0:
        raise ValueError("window must be a positive integer")


    df = df.copy()

    if column_name is None:
        column_name = f"volatility_{window}"

    df[column_name] = df[return_col].rolling(window=window).std()

    return df
