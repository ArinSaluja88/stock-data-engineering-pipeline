import pandas as pd
from sqlalchemy import create_engine

df=pd.read_csv("processed_stock_data.csv")
engine=create_engine("postgresql://as@localhost:5432/stockdb")

df.to_sql(
    "stock_prices",
    engine,
    if_exists="replace",
    index=False
)

print("Data loaded into database")

