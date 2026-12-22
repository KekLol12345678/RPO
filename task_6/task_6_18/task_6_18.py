import psycopg2
import pandas as pd
from sqlalchemy import create_engine

ENGINE = create_engine("postgresql+psycopg2://postgres:student@localhost:5435/student_task")

query = """
    SELECT
        p.id,
        p.name AS product_name,
        p.category,
        pr.price
    FROM prices pr
    JOIN products p ON pr.product_id = p.id
"""

df = pd.read_sql(query, ENGINE)

print("Среднее:", round(df["price"].mean(), 2), "руб.")
print("Медиана:", round(df["price"].median(), 2), "руб.")
print("Ст. отклонение:", round(df["price"].std(), 2), "руб.")
print("Минимум:", round(df["price"].min(), 2), "руб.")
print("Максимум:", round(df["price"].max(), 2), "руб.")

q1 = df["price"].quantile(0.25)
q2 = df["price"].quantile(0.50)
q3 = df["price"].quantile(0.75)
iqr = q3 - q1

print("\nQ1:", round(q1, 2), "руб.")
print("Q2:", round(q2, 2), "руб.")
print("Q3:", round(q3, 2), "руб.")
print("IQR:", round(iqr, 2), "руб.")

print("\nТовары с ценой выше Q3:")
print(df[df["price"] > q3][["product_name", "category", "price"]])

by_category = df.groupby("category")["price"].agg(
    count="count",
    mean="mean",
    median="median",
    std="std"
).round(2).sort_values("mean", ascending=False)

print("\nСтатистика по категориям:")
print(by_category)

by_product = df.groupby("product_name")["price"].agg(
    min_price="min",
    max_price="max"
)
by_product["diff"] = by_product["max_price"] - by_product["min_price"]

print("\nТовары с наибольшим разбросом цен:")
print(by_product.sort_values("diff", ascending=False).head(5))
