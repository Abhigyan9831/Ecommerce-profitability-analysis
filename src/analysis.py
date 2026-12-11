import pandas as pd
import sqlite3

conn = sqlite3.connect("data/processed/ecommerce.db")
df = pd.read_sql(
    """
    SELECT category, sub_category,
    SUM(sales) AS gmv,
    SUM(profit) AS gross_profit,
    AVG(discount) AS avg_discount
    FROM superstore
    GROUP BY category, sub_category""", conn)

df["margin_pct"] = (df["gross_profit"] / df["gmv"] * 100).round(1)
df["avg_discount_pct"] = (df["avg_discount"] * 100).round(1)

high_sales = df["gmv"] >= df["gmv"].median()
low_margin = df["margin_pct"] < 10
df["flag"] = (high_sales & low_margin)

problem = df[df["flag"]].sort_values("gmv", ascending=False)

print(df.sort_values("margin_pct").to_string(index=False))
print("\nHigh sales, low profit:")
print(problem[["category", "sub_category", "gmv", "margin_pct", "avg_discount_pct"]].to_string(index=False))

df.to_csv("data/processed/category_profitability.csv", index=False)





