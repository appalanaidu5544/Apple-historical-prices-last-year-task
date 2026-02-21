# Apple (AAPL) Historical Prices

## Task Overview

This project fetches historical closing prices of Apple Inc. (AAPL)
from 2025-02-10 to 2026-02-10 using the yfinance package.

It then generates a line chart using matplotlib.

## Files

- fetch_prices.py → Fetches data and saves JSON
- chart.py → Generates chart.png
- historicalPrices.json → Generated data file
- chart.png → Generated chart image

## How to Run

1. Install dependencies:
   pip install -r requirements.txt

2. Fetch prices:
   python fetch_prices.py

3. Generate chart:
   python chart.py
