import yfinance as yf
import pandas as pd

ticker="AAPL"

data=yf.download(ticker, start="2023-01-01", end="2026-01-01")
data.to_csv("raw_stock_data.csv")
print("Data Extraction Completed")
