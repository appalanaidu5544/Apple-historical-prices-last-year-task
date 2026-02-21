import yfinance as yf
import json

TICKER = "AAPL"
START_DATE = "2025-02-10"
END_DATE = "2026-02-10"

def fetch_historical_prices():
    # Download data
    data = yf.download(TICKER, start=START_DATE, end=END_DATE)

    # If columns are multi-index, flatten them
    if isinstance(data.columns, tuple) or hasattr(data.columns, "levels"):
        data.columns = data.columns.get_level_values(0)

    prices = []

    for date, row in data.iterrows():
        prices.append({
            "Date": date.strftime("%Y-%m-%d"),
            "Close": float(row["Close"])
        })

    # Save JSON
    with open("historicalPrices.json", "w") as f:
        json.dump(prices, f, indent=4)

    print("✅ Data successfully saved to historicalPrices.json")

if __name__ == "__main__":
    fetch_historical_prices()