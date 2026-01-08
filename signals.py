import pandas as pd



"""
Module to generate trading singnals based on analytics.
- Moving avgerage crossover.
- Momentum-based signals.
- combine multiple signals into a single actionalble signals.
"""


def generate_ma_crossover_signals(
        df:pd.DataFrame,
        fast_col : str = 'ma_fast',
        slow_col : str = 'ma_slow'
) -> pd.DataFrame :
    """
    Generates Buy/Sell signals based on MA crossover. 

    Logic :
    - BUY (1)  -> fast MA crosses above slow MA
    - SELL (-1) -> fast MA crosses below slow MA
    - HOLD (0) -> otherwise

    Parameters:
    - df: DataFrame containing fast_col and slow_col
    - fast_col: column name for fast MA
    - slow_col: column name for slow MA

    Returns:
    - df_copy with new column 'ma_signal'

    
    """

    df_copy = df
    df_copy["ma_signal"] = 0

    # BUY
    df_copy.loc[
        (df_copy[fast_col].shift(1) <= df_copy[slow_col].shift(1)) &
        (df_copy[fast_col] > df_copy[slow_col]), "ma_signal"
    ] = 1


    # SELL
    df_copy.loc[
        (df_copy[fast_col].shift(1) >= df_copy[slow_col].shift(1)) &
        (df_copy[fast_col] < df_copy[slow_col]), "ma_signal"
    ] = -1

    return df_copy

def generate_momentum_signals(
    df: pd.DataFrame, 
    momentum_col: str = "momentum_7", 
    threshold: float = 0.0
) -> pd.DataFrame:
    """
    Generates signals based on momentum indicator.

    Logic:
    - momentum > threshold -> BUY
    - momentum < -threshold -> SELL
    - otherwise HOLD

    Parameters:
    - df: DataFrame with momentum_col
    - momentum_col: column name
    - threshold: minimum momentum to trigger action

    Returns:
    - df_copy with new column 'momentum_signal'
    """
    df_copy = df.copy()
    df_copy["momentum_signal"] = 0

    df_copy.loc[df_copy[momentum_col] > threshold, "momentum_signal"] = 1
    df_copy.loc[df_copy[momentum_col] < -threshold, "momentum_signal"] = -1

    return df_copy


def combine_signals(
    df: pd.DataFrame, 
    ma_signal_col: str = "ma_signal", 
    momentum_signal_col: str = "momentum_signal"
) -> pd.DataFrame:
    """
    Combines multiple signals into a single actionable signal.
    Logic: sum of signals, capped to [-1, 1]

    Parameters:
    - df: DataFrame with multiple signal columns
    - ma_signal_col: MA signal column name
    - momentum_signal_col: Momentum signal column name

    Returns:
    - df_copy with new column 'final_signal'
    """
    df_copy = df.copy()

    df_copy["final_signal"] = df_copy[ma_signal_col].fillna(0) + df_copy[momentum_signal_col].fillna(0)
    # Cap signals to [-1, 1]
    df_copy["final_signal"] = df_copy["final_signal"].clip(-1, 1)

    return df_copy
