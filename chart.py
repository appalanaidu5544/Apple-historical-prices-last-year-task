import json
import matplotlib.pyplot as plt
from datetime import datetime

def generate_chart():
    # Load JSON data
    with open("historicalPrices.json", "r") as f:
        data = json.load(f)

    # Extract Date and Close
    dates = [datetime.strptime(item["Date"], "%Y-%m-%d") for item in data]
    closes = [item["Close"] for item in data]

    # Create plot
    plt.figure(figsize=(12, 6))
    plt.plot(dates, closes)

    # Required labels from PDF
    plt.xlabel("Date")
    plt.ylabel("Close (USD)")
    plt.title("Apple (AAPL) – Historical close prices (last year)")

    plt.xticks(rotation=45)
    plt.tight_layout()

    # Save chart
    plt.savefig("chart.png")

    print("Chart saved as chart.png")

if __name__ == "__main__":
    generate_chart()