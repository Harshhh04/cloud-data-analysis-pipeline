import pandas as pd
import os


BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

INPUT_PATH = os.path.join(BASE_DIR, "data", "raw", "retail_orders.csv")
OUTPUT_DIR = os.path.join(BASE_DIR, "data", "processed")
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "category_summary.csv")

os.makedirs(OUTPUT_DIR, exist_ok=True)


df = pd.read_csv(INPUT_PATH)


df.columns = (
    df.columns
    .str.strip()
    .str.lower()
    .str.replace(" ", "_")
)


df["order_date"] = pd.to_datetime(df["order_date"])


df["sales"] = (
    df["list_price"]
    * df["quantity"]
    * (1 - df["discount_percent"] / 100)
)

df["cost"] = df["cost_price"] * df["quantity"]
df["profit"] = df["sales"] - df["cost"]


summary = (
    df.groupby("category")
    .agg(
        total_sales=("sales", "sum"),
        total_profit=("profit", "sum"),
        total_orders=("order_id", "nunique")
    )
    .reset_index()
)


summary.to_csv(OUTPUT_PATH, index=False)

print(" Retail data analysis completed successfully")
print(f" Output saved at: {OUTPUT_PATH}")