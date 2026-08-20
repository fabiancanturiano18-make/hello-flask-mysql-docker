import os
import time

import pymysql
from flask import Flask, jsonify

app = Flask(__name__)

DB_HOST = os.getenv("DB_HOST", "db")
DB_PORT = int(os.getenv("DB_PORT", "3306"))
DB_USER = os.getenv("DB_USER", "hello_user")
DB_PASSWORD = os.getenv("DB_PASSWORD", "hello_password")
DB_NAME = os.getenv("DB_NAME", "hello_db")


def get_connection(retries=10, delay=3):
    """Intenta conectarse a MySQL con reintentos, ya que el contenedor
    de la app puede levantarse antes que el de la base de datos."""
    last_error = None
    for attempt in range(1, retries + 1):
        try:
            return pymysql.connect(
                host=DB_HOST,
                port=DB_PORT,
                user=DB_USER,
                password=DB_PASSWORD,
                database=DB_NAME,
                connect_timeout=5,
            )
        except pymysql.MySQLError as err:
            last_error = err
            time.sleep(delay)
    raise last_error


def init_db():
    conn = get_connection()
    try:
        with conn.cursor() as cursor:
            cursor.execute(
                """
                CREATE TABLE IF NOT EXISTS visits (
                    id INT AUTO_INCREMENT PRIMARY KEY,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                )
                """
            )
        conn.commit()
    finally:
        conn.close()


@app.route("/")
def hello_world():
    conn = get_connection()
    try:
        with conn.cursor() as cursor:
            cursor.execute("INSERT INTO visits () VALUES ()")
            conn.commit()
            cursor.execute("SELECT COUNT(*) FROM visits")
            total_visits = cursor.fetchone()[0]
    finally:
        conn.close()

    return jsonify(
        {
            "message": "Hola Mundo desde Flask + MySQL",
            "total_visits": total_visits,
        }
    )


@app.route("/health")
def health():
    return jsonify({"status": "ok"})


if __name__ == "__main__":
    init_db()
    app.run(host="0.0.0.0", port=5000)
