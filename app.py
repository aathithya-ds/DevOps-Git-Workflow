<<<<<<< HEAD

=======
import os
from flask import Flask, jsonify

app = Flask(__name__)


# Calculator functions
>>>>>>> 082a522 (Add Docker containerization with PostgreSQL)
def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


def multiply(a, b):
    return a * b


def divide(a, b):
    if b == 0:
        raise ValueError("Cannot divide by zero")
    return a / b


def is_even(number):
    return number % 2 == 0
<<<<<<< HEAD
=======


# Database connection
def get_db_connection():
    import psycopg
    return psycopg.connect(
        host=os.getenv("DB_HOST", "localhost"),
        dbname=os.getenv("DB_NAME", "devops_db"),
        user=os.getenv("DB_USER", "devops_user"),
        password=os.getenv("DB_PASSWORD", "devops_password"),
        port=os.getenv("DB_PORT", "5432"),
        connect_timeout=5
    )


# Home page
@app.route("/")
def home():
    return jsonify({
        "message": "DevOps Calculator Application",
        "status": "Running"
    })


# Database health check
@app.route("/health")
def health():
    try:
        with get_db_connection() as connection:
            with connection.cursor() as cursor:
                cursor.execute("SELECT 1")
                cursor.fetchone()

        return jsonify({
            "application": "healthy",
            "database": "connected"
        }), 200

    except Exception:
        return jsonify({
            "application": "running",
            "database": "disconnected"
        }), 503


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
>>>>>>> 082a522 (Add Docker containerization with PostgreSQL)
