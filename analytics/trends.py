import pandas as pd


def simple_moving_average(
        df:pd.DataFrame, window:int, column_name:str | None = None
           ) -> pd.DataFrame:
    
    """
    Computes simple moving average  over a specified window.

    Parameters
    ----------
    df : pd.DataFrame
        DataFrame containing 'price' column
    window : int
        Number of periods for moving average
    column_name : str, optional
        Custom output column name

    Returns
    -------
    pd.DataFrame
        DataFrame with an additional moving average column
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

    if column_name is None:
        column_name = f"mv_{window}"

    df[column_name] = df["price"].rolling(window=window).mean()

    return df 



def exponential_moving_average(
        df:pd.DataFrame, window:int, column_name:str | None = None
           ) -> pd.DataFrame:
    
    """
    Computes exponential_moving_average  over a specified window.

    Parameters
    ----------
    df : pd.DataFrame
        DataFrame containing 'price' column
    window : int
        Number of periods for moving average
    column_name : str, optional
        Custom output column name

    Returns
    -------
    pd.DataFrame
        DataFrame with an additional exponential moving average column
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

    if column_name is None:
        column_name = f"ema_{window}"

    df[column_name] = df["price"].ewm(span=window, adjust=False).mean()

    return df 



def price_momentum(
        df: pd.DataFrame, window: int, column_name: str | None = None
        ) -> pd.DataFrame:
    
    """
    Computes price momentum over a specified window.

    Formula:
        momentum_t = price_t - price_{t-window}

    Parameters
    ----------
    df : pd.DataFrame
        DataFrame containing 'price' column
    window : int
        Number of periods
    column_name : str, optional
        Custom output column name

    Returns
    -------
    pd.DataFrame
        DataFrame with an additional momentum column
    """

    
    if "price" not in df.columns:
        raise ValueError(
            "Input DataFrame must contain 'price' column"
            )

    if not isinstance(window, int) or window <= 0:
        raise ValueError(
            "window must be a positive integer"
            )

    df = df.copy()

    if column_name is None:
        column_name = f"momentum_{window}"

    df[column_name] = df["price"] - df["price"].shift(window)

    return df


def ma_crossover(
    df: pd.DataFrame,
    short_ma_col: str,
    long_ma_col: str,
    column_name: str | None = None
) -> pd.DataFrame:
    """
    Computes moving average crossover between short-term and long-term MAs.

    Formula:
        crossover = short_ma - long_ma

    Parameters
    ----------
    df : pd.DataFrame
        DataFrame containing moving average columns
    short_ma_col : str
        Name of short-term moving average column
    long_ma_col : str
        Name of long-term moving average column
    column_name : str, optional
        Custom output column name

    Returns
    -------
    pd.DataFrame
        DataFrame with an additional crossover column
    """

    for col in [short_ma_col, long_ma_col]:
        if col not in df.columns:
            raise ValueError(f"Input DataFrame must contain '{col}' column")

    df = df.copy()

    if column_name is None:
        column_name = f"ma_crossover"

 
    df[column_name] = df[short_ma_col] - df[long_ma_col]

    return df

def price_distance_from_ma(
    df: pd.DataFrame,
    ma_col: str,
    column_name: str | None = None
) -> pd.DataFrame:
    """
    Computes the distance between price and a moving average.

    Formula:
        price_distance = price - moving_average

    Parameters
    ----------
    df : pd.DataFrame
        DataFrame containing 'price' and the moving average column
    ma_col : str
        Name of moving average column
    column_name : str, optional
        Custom output column name

    Returns
    -------
    pd.DataFrame
        DataFrame with an additional price distance column
    """

    if "price" not in df.columns:
        raise ValueError("Input DataFrame must contain 'price' column")

    if ma_col not in df.columns:
        raise ValueError(f"Input DataFrame must contain '{ma_col}' column")

    df = df.copy()

    if column_name is None:
        column_name = f"price_distance_{ma_col}"


    df[column_name] = df["price"] - df[ma_col]

    return df
