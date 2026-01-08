from api_client import TimeSeriesAPIClient
from analytics  import (daily_returns , 
                        log_returns , 
                        cumulative_returns , 
                        rolling_returns ,
                        simple_moving_average   ,
                        exponential_moving_average , 
                        price_momentum ,
                        ma_crossover,
                        price_distance_from_ma ,
                        compute_rolling_volatility)

from Visualization import (
    plot_price_with_moving_averages,
    plot_cumulative_returns,
    plot_returns,
    plot_rolling_volatility,
    plot_ma_crossover
)



def build_analytics_dataframe(
        client,
        short_window: int = 3,
        long_window: int = 7,
        momentum_window: int = 7
        ):
    # ---- Data Layer -----
    df = client.get_time_series()

    # ---- Return Layer ----
    df = daily_returns(df)
    df = log_returns(df)
    df = cumulative_returns(df)
    df = rolling_returns(df,7)

    # ---- Trends Layer ----
    df = simple_moving_average(df, short_window, "ma_fast")
    df = simple_moving_average(df, long_window, "ma_slow")
    df = exponential_moving_average(df ,momentum_window)
    df = price_momentum(df , momentum_window)
    df = ma_crossover(df , "ma_fast" , "ma_slow" , "ma_crossover" )
    df = price_distance_from_ma(df,"ma_slow")


    # ---- Volatility Layers ----
    df = compute_rolling_volatility(df)
    return df



if __name__ == "__main__":
    client = TimeSeriesAPIClient(
        asset_id = "bitcoin",
        currency = 'inr',
        days = 15
        )
    
    df = build_analytics_dataframe(client)

    # analytics data
    print(df.head(10))

    print(df.tail(10))
    
    # visulization
    plot_price_with_moving_averages(df)
    plot_cumulative_returns(df)
    plot_returns(df)
    plot_rolling_volatility(df)
    plot_ma_crossover(df)
