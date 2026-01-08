import pandas as pd
import numpy as np


"""
Module to evaluate trading strategies based on signals.
- Computes positions
- Computes strategy returns
- Computes performance metrics (total return, drawdown)
"""



def compute_positions(
    df: pd.DataFrame, 
    signal_col: str = "final_signal"
) -> pd.DataFrame:
    """
    Compute position based on signals.
    Logic:
    - 1 -> long
    - -1 -> flat/short (optional)
    - 0 -> hold previous position

    Parameters:
    - df: DataFrame containing signal_col
    - signal_col: column name with trading signals

    Returns:
    - df_copy with new column 'position'
    """
    df_copy = df.copy()
    df_copy["position"] = df_copy[signal_col].fillna(0)
    df_copy["position"] = df_copy["position"].replace(to_replace=0, method="ffill")  # hold previous
    df_copy["position"] = df_copy["position"].fillna(0)  # initial rows
    return df_copy


def compute_strategy_returns(
    df: pd.DataFrame, 
    returns_col: str = "daily_return",
    position_col: str = "position"
) -> pd.DataFrame:
    """
    Compute strategy returns based on positions and daily returns.

    Parameters:
    - df: DataFrame with returns and positions
    - returns_col: column name of daily returns
    - position_col: column name of positions

    Returns:
    - df_copy with 'strategy_return' and 'strategy_cum_return'
    """
    df_copy = df.copy()
    df_copy["strategy_return"] = df_copy[returns_col] * df_copy[position_col]
    df_copy["strategy_cum_return"] = (1 + df_copy["strategy_return"]).cumprod() - 1
    return df_copy


def compute_performance_metrics(
    df: pd.DataFrame, 
    strategy_return_col: str = "strategy_return"
) -> dict:
    """
    Compute key performance metrics for a strategy.

    Metrics:
    - total_return
    - max_drawdown
    - annualized Sharpe ratio (optional)

    Parameters:
    - df: DataFrame with strategy returns
    - strategy_return_col: column name of strategy returns

    Returns:
    - metrics: dict
    """
    strategy_returns = df[strategy_return_col].dropna()
    
    total_return = (1 + strategy_returns).prod() - 1
    
    # Max Drawdown
    cumulative = (1 + strategy_returns).cumprod()
    peak = cumulative.cummax()
    drawdown = (cumulative - peak) / peak
    max_drawdown = drawdown.min()
    
    # Sharpe ratio (assume daily returns, 252 trading days)
    if strategy_returns.std() != 0:
        sharpe_ratio = (strategy_returns.mean() / strategy_returns.std()) * np.sqrt(252)
    else:
        sharpe_ratio = np.nan

    metrics = {
        "total_return": total_return,
        "max_drawdown": max_drawdown,
        "sharpe_ratio": sharpe_ratio
    }

    return metrics



