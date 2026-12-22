import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from sqlalchemy import create_engine

engine = create_engine("postgresql+psycopg2://postgres:student@localhost:5435/student_task")

df_products = pd.read_sql("""
    SELECT p.name AS product, p.category, pr.price
    FROM prices pr
    JOIN products p ON pr.product_id = p.id
""", engine)

df_categories = pd.read_sql("""
    SELECT p.category, COUNT(pr.id) AS total, ROUND(AVG(pr.price)::numeric, 2) AS avg_price
    FROM prices pr
    JOIN products p ON pr.product_id = p.id
    GROUP BY p.category
    ORDER BY avg_price DESC
""", engine)

df_anomalies = pd.read_sql("""
    SELECT p.name AS product, p.category
    FROM products p
    LEFT JOIN prices pr ON p.id = pr.product_id
    WHERE pr.id IS NULL
""", engine)

fig, axes = plt.subplots(2, 2, figsize=(14, 10))
fig.suptitle("Анализ student_task", fontsize=16, fontweight="bold")

axes[0, 0].hist(df_products["price"], bins=20, color="#4a90d9", edgecolor="white")
axes[0, 0].axvline(df_products["price"].mean(), color="red", linestyle="--", label="Среднее")
axes[0, 0].axvline(df_products["price"].median(), color="orange", linestyle="--", label="Медиана")
axes[0, 0].set_title("Распределение цен")
axes[0, 0].set_xlabel("Цена")
axes[0, 0].set_ylabel("Количество")
axes[0, 0].legend()

axes[0, 1].bar(df_categories["category"], df_categories["avg_price"], color="#2ecc71", edgecolor="white")
axes[0, 1].set_title("Средняя цена по категориям")
axes[0, 1].set_xlabel("Категория")
axes[0, 1].set_ylabel("Средняя цена")
axes[0, 1].tick_params(axis="x", rotation=45)

axes[1, 0].hist(df_products["price"], bins=20, color="#f0ad4e", edgecolor="white")
axes[1, 0].axvline(df_products["price"].min(), color="red", linestyle="--", label="Минимум")
axes[1, 0].axvline(df_products["price"].max(), color="green", linestyle="--", label="Максимум")
axes[1, 0].set_title("Минимум и максимум цен")
axes[1, 0].set_xlabel("Цена")
axes[1, 0].set_ylabel("Количество")
axes[1, 0].legend()

if len(df_anomalies) > 0:
    axes[1, 1].bar(df_anomalies["product"], df_anomalies["product"].apply(lambda x: 1), color="#d9534f")
    axes[1, 1].set_title("Товары без цен (аномалии)")
    axes[1, 1].tick_params(axis="x", rotation=45)
else:
    axes[1, 1].text(0.5, 0.5, "Аномалии не обнаружены", ha="center", va="center", fontsize=12)
    axes[1, 1].set_title("Аномалии")

plt.tight_layout()
plt.savefig("task_7_data_analysis.png", dpi=150)
print("График сохранён: task_7_data_analysis.png")

print("\nВыводы:")
print("1. Распределение цен показывает среднее и медиану.")
print("2. Средняя цена по категориям — сравнение категорий.")
print("3. Минимум и максимум показывают разброс цен.")
print("4. Аномалии — товары без цен.")
