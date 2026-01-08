import pandas as pd
import numpy as np


def daily_returns(df : pd.DataFrame) -> pd.DataFrame :

    """
    Computes day-over-day percentage returns.

    Formula:
        (price_today - price_yesterday) / price_yesterday

    Parameters
    ----------
    df : pd.DataFrame
        Validated DataFrame containing 'price' column

    Returns
    -------
    pd.DataFrame
        DataFrame with an additional 'daily_return' column
    """

    if "price" not in df.columns:
        raise ValueError(
            'dataframe must contain "price" columns'
        )

    df = df.copy()

    df["daily_return"] = df["price"].pct_change()

    return df


def log_returns(df : pd.DataFrame) ->  pd.DataFrame :

    """
    Computes log returns for time series price data.

    Formula:
        log_return = ln(price_t / price_{t-1})

    Parameters
    ----------
    df : pd.DataFrame
        DataFrame containing a 'price' column

    Returns
    -------
    pd.DataFrame
        DataFrame with an additional 'log_return' column
    """


    if "price" not in df.columns:
        raise ValueError(
            'dataframe must contain "price" columns'
        )
    
    df = df.copy()


    df["log_return"] = np.log(df["price"] / df["price"].shift(1))

    return df


def cumulative_returns(df : pd.DataFrame) ->  pd.DataFrame :

    """
    Computes cumulative returns from daily returns.

    Formula:
        cumulative_return_t = (1 + r_1) * (1 + r_2) * ... * (1 + r_t) - 1

    Parameters
    ----------
    df : pd.DataFrame
        DataFrame containing 'daily_return' column

    Returns
    -------
    pd.DataFrame
        DataFrame with an additional 'cumulative_return' column
    """


    if "daily_return" not in df.columns:
        raise ValueError(
            'dataframe must contain "daily_return" columns'
            'Run daily_returns() first'
        )
    
    df = df.copy()


    df["cumulative_returns"] = (1 + df["daily_return"].fillna(0)).cumprod() - 1

    return df


def rolling_returns(df : pd.DataFrame , window: int) ->  pd.DataFrame :

    """
    Computes rolling returns over a specified window.

    Formula:
        rolling_return_t = (price_t / price_{t-window}) - 1

    Parameters
    ----------
    df : pd.DataFrame
        DataFrame containing 'price' column
    window : int
        Rolling window size (number of periods)

    Returns
    -------
    pd.DataFrame
        DataFrame with an additional rolling return column
    """


    if "price" not in df.columns:
        raise ValueError(
            'dataframe must contain price columns'
        )
    
    if not isinstance(window , int) or window <= 0:
        raise ValueError(
            'Window must be positive value'
        )
    
    df = df.copy()

    column_name = f"rolling_return_{window}"


    df[column_name] = df["price"] / df["price"].shift(window) - 1

    return df




