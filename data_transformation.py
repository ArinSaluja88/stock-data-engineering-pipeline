import pandas as pd
df=pd.read_csv("raw_stock_data.csv")
df["Close"]=pd.to_numeric(df["Close"], errors="coerce")

df["Daily_Return"]=df["Close"].pct_change()

df["MA_20"]=df["Close"].rolling(window=20).mean()
df["MA_50"]=df["Close"].rolling(window=50).mean()

df["Volatility"]=df["Daily_Return"].rolling(window=20).std()

df.to_csv("processed_stock_data.csv", index=False)

print("Data transformation completed")
