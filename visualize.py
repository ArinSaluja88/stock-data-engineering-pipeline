import pandas as pd
import matplotlib.pyplot as plt

df=pd.read_csv("processed_stock_data.csv")

plt.figure()
plt.plot(df["Close"], label="Close price")
plt.plot(df["MA_20"], label="20 Day MA")
plt.plot(df["MA_50"], label="50 Day MA")

plt.legend()
plt.title("Stock Trend Analysis")
plt.show()
