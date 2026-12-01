import sqlite3
from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
CSV_PATH = ROOT / "data" / "orders.csv"
DB_PATH = ROOT / "retail.db"

def extract(path=CSV_PATH):
    """Read raw sales data from CSV."""
    return pd.read_csv(path)

def transform(df):
    """Clean, validate, and add calculated sales amount."""
    df = df.copy()
    df = df.drop_duplicates(subset=["order_id"])
    df = df.dropna(subset=["order_id", "order_date", "customer_id", "product", "quantity", "unit_price"])
    df["order_date"] = pd.to_datetime(df["order_date"], errors="coerce")
    df["quantity"] = pd.to_numeric(df["quantity"], errors="coerce")
    df["unit_price"] = pd.to_numeric(df["unit_price"], errors="coerce")
    df = df.dropna(subset=["order_date", "quantity", "unit_price"])
    df = df[(df["quantity"] > 0) & (df["unit_price"] >= 0)]
    df["sales_amount"] = df["quantity"] * df["unit_price"]
    df["order_date"] = df["order_date"].dt.strftime("%Y-%m-%d")
    return df

def load(df, db_path=DB_PATH):
    """Load the cleaned dataset into SQLite."""
    with sqlite3.connect(db_path) as conn:
        df.to_sql("orders", conn, if_exists="replace", index=False)

def main():
    raw = extract()
    clean = transform(raw)
    load(clean)
    print(f"Pipeline completed: {len(raw)} raw rows -> {len(clean)} clean rows")
    print(f"Database saved at: {DB_PATH}")

if __name__ == "__main__":
    main()
