"""Academic practice project: stock feature engineering starter.
Educational only - not financial advice.
"""

def moving_average(prices, window):
    return [sum(prices[i-window+1:i+1]) / window for i in range(window-1, len(prices))]

def daily_returns(prices):
    return [(prices[i] - prices[i-1]) / prices[i-1] for i in range(1, len(prices))]

def make_sequences(prices, window=5):
    """Sliding windows for LSTM: X = past window, y = next price."""
    X, y = [], []
    for i in range(len(prices) - window):
        X.append(prices[i:i+window])
        y.append(prices[i+window])
    return X, y

if __name__ == "__main__":
    sample_prices = [100, 102, 101, 105, 107, 106, 110, 112]
    print("MA3:", moving_average(sample_prices, 3))
    print("Returns:", [round(r, 4) for r in daily_returns(sample_prices)])
    X, y = make_sequences(sample_prices, window=3)
    print("Sequences:", list(zip(X, y)))
    # Next: scale data, train LSTM, compare RMSE vs naive last-value baseline.
