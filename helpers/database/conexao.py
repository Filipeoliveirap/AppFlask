import psycopg2
import psycopg2.extras
import sys
import os


sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))
from flask import g
from aplication import app
import os

# Pegue essas informações do seu PostgreSQL
DATABASE_CONFIG = {
    "host": "localhost",      # ou "127.0.0.1"
    "database": "censoescolar",
    "user": "filipe",
    "password": "123456",
    "port": 5433,
}


def get_connection():
    conn = getattr(g, "_database", None)
    if conn is None:
        conn = g._database = psycopg2.connect(
            host=DATABASE_CONFIG["host"],
            database=DATABASE_CONFIG["database"],
            user=DATABASE_CONFIG["user"],
            password=DATABASE_CONFIG["password"],
            port=DATABASE_CONFIG["port"],
            cursor_factory=psycopg2.extras.RealDictCursor 
        )
    return conn

@app.teardown_appcontext
def close_connection(exception):
    conn = getattr(g, "_database", None)
    if conn is not None:
        conn.close()
