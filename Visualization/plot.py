import matplotlib.pyplot as plt


def plot_price_with_moving_averages(df):
    plt.figure(figsize=(12, 6))

    plt.plot(df["timestamps"], df["price"], label="Price")
    plt.plot(df["timestamps"], df["ma_fast"], label="Fast MA")
    plt.plot(df["timestamps"], df["ma_slow"], label="Slow MA")
    plt.plot(df["timestamps"], df["ema_7"], label="EMA 7")

    plt.title("Price with Moving Averages")
    plt.xlabel("Time")
    plt.ylabel("Price")
    plt.legend()
    plt.grid(True)
    plt.show()



def plot_cumulative_returns(df):
    plt.figure(figsize=(12, 5))

    plt.plot(df["timestamps"], df["cumulative_returns"])

    plt.title("Cumulative Returns Over Time")
    plt.xlabel("Time")
    plt.ylabel("Cumulative Return")
    plt.grid(True)
    plt.show()





def plot_cumulative_returns(df):
    plt.figure(figsize=(12, 5))

    plt.plot(df["timestamps"], df["cumulative_returns"])

    plt.title("Cumulative Returns Over Time")
    plt.xlabel("Time")
    plt.ylabel("Cumulative Return")
    plt.grid(True)
    plt.show()



def plot_returns(df):
    plt.figure(figsize=(12, 5))

    plt.plot(df["timestamps"], df["daily_return"])
    plt.axhline(0)

    plt.title("Returns Over Time")
    plt.xlabel("Time")
    plt.ylabel("Return")
    plt.grid(True)
    plt.show()





def plot_rolling_volatility(df):
    plt.figure(figsize=(12, 5))

    plt.plot(df["timestamps"], df["volatility_7"])

    plt.title("Rolling Volatility (7-period)")
    plt.xlabel("Time")
    plt.ylabel("Volatility")
    plt.grid(True)
    plt.show()






def plot_ma_crossover(df):
    plt.figure(figsize=(12, 6))

    plt.plot(df["timestamps"], df["price"], label="Price")
    plt.plot(df["timestamps"], df["ma_fast"], label="Fast MA")
    plt.plot(df["timestamps"], df["ma_slow"], label="Slow MA")

    bullish = df["ma_fast"] > df["ma_slow"]

    plt.fill_between(
        df["timestamps"],
        df["price"].min(),
        df["price"].max(),
        where=bullish,
        alpha=0.1
    )

    plt.title("Moving Average Crossover Signal")
    plt.legend()
    plt.grid(True)
    plt.show()
