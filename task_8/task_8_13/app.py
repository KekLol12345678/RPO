from flask import Flask, render_template, jsonify, Response
import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from sqlalchemy import create_engine
import io

app = Flask(__name__)

# Подключение к вашей базе student_task (порт 5435)
ENGINE = create_engine("postgresql+psycopg2://postgres:student@localhost:5435/student_task")

def get_prices():
    return pd.read_sql("SELECT * FROM prices;", ENGINE)

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/api/test")
def test():
    return jsonify({"ok": True})

# --- Статистика (числа) ---

@app.route("/api/value/mean")
def mean_price():
    df = get_prices()
    return jsonify({"metric": "Среднее", "value": round(df["price"].mean(), 2)})

@app.route("/api/value/median")
def median_price():
    df = get_prices()
    return jsonify({"metric": "Медиана", "value": round(df["price"].median(), 2)})

@app.route("/api/total")
def total_rows():
    df = get_prices()
    return jsonify({"metric": "Количество", "value": len(df)})

# --- Графики ---

@app.route("/api/chart/histogram")
def chart_histogram():
    df = get_prices()
    mean = df["price"].mean()
    median = df["price"].median()

    fig, ax = plt.subplots(figsize=(8, 5))
    ax.hist(df["price"], bins=20, color="#2A9D8F", edgecolor="white")
    ax.axvline(mean, color="red", linestyle="--", label=f"Среднее: {mean:.2f}")
    ax.axvline(median, color="orange", linestyle="--", label=f"Медиана: {median:.2f}")
    ax.set_title("Распределение цен")
    ax.set_xlabel("Цена")
    ax.set_ylabel("Количество")
    ax.legend()

    buf = io.BytesIO()
    plt.tight_layout()
    plt.savefig(buf, format="png")
    plt.close(fig)
    buf.seek(0)
    return Response(buf.getvalue(), mimetype="image/png")

@app.route("/api/chart/bars")
def chart_bars():
    df = get_prices()
    grouped = df.groupby("product_id")["price"].mean().head(10)

    fig, ax = plt.subplots(figsize=(8, 5))
    grouped.plot(kind="bar", ax=ax, color="#2A9D8F")
    ax.axhline(df["price"].mean(), color="red", linestyle="--", label=f"Среднее: {df['price'].mean():.2f}")
    ax.set_title("Средняя цена по товарам (первые 10)")
    ax.set_xlabel("product_id")
    ax.set_ylabel("Цена")
    ax.legend()

    buf = io.BytesIO()
    plt.tight_layout()
    plt.savefig(buf, format="png")
    plt.close(fig)
    buf.seek(0)
    return Response(buf.getvalue(), mimetype="image/png")

if __name__ == "__main__":
    app.run(debug=True)
