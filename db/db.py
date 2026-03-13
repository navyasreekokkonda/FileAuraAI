import sqlite3
import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DB_PATH = os.path.join(BASE_DIR, "db", "fileaura.db")

def get_connection():
    return sqlite3.connect(DB_PATH)

def init_db():
    os.makedirs(os.path.dirname(DB_PATH), exist_ok=True)
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
    CREATE TABLE IF NOT EXISTS deletion_tasks (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        file_path TEXT,
        delete_at TEXT,
        status TEXT
    )
    """)

    conn.commit()
    conn.close()