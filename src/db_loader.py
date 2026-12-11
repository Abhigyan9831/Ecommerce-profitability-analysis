
import pandas as pd
from sqlalchemy import create_engine

df = pd.read_csv("data/raw/Sample_Superstore.csv", encoding="latin-1")
df.columns = df.columns.str.strip().str.lower().str.replace(r"[ -]", "_", regex=True)
print(f"Superstore: {len(df)} rows, {len(df.columns)} columns")
print(df.columns.tolist())

engine = create_engine("sqlite:///data/processed/ecommerce.db")
df.to_sql("superstore", engine, if_exists="replace", index=False)
print(len(df), "rows loaded")
