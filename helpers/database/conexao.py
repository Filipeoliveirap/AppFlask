import sqlite3
from flask import g
from helpers.aplication import app

DATABASE = "censoescolar.db"

def make_dicts(cursor, row):
    return {cursor.description[idx][0]: value for idx, value in enumerate(row)}

def get_connection():
    conn = getattr(g, "_database", None)
    if conn is None:
        conn = g._database = sqlite3.connect(DATABASE)
        conn.row_factory = make_dicts
    return conn

@app.teardown_appcontext
def close_connection(exception):
    conn = getattr(g, "_database", None)
    if conn is not None:
        conn.close()
