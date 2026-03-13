import sqlite3
import os
from datetime import datetime

# =========================================
# DATABASE PATH
# =========================================
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DB_DIR = os.path.join(BASE_DIR, "db")
DB_PATH = os.path.join(DB_DIR, "fileaura.db")


# =========================================
# INITIALIZE DATABASE
# =========================================
def init_db():
    os.makedirs(DB_DIR, exist_ok=True)

    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS deletion_tasks (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            file_path TEXT,
            delete_at TEXT,
            status TEXT
        )
    """)

    conn.commit()
    conn.close()


# =========================================
# ADD TASK TO QUEUE
# =========================================
def add_deletion_task(file_path, delete_at):
    init_db()

    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO deletion_tasks (file_path, delete_at, status)
        VALUES (?, ?, ?)
    """, (file_path, delete_at, "QUEUED"))

    conn.commit()
    conn.close()


# =========================================
# GET ONLY QUEUED FILES (IMPORTANT)
# =========================================
def get_queued_tasks():
    init_db()

    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute("""
        SELECT id, file_path, delete_at
        FROM deletion_tasks
        WHERE status = 'QUEUED'
        ORDER BY delete_at
    """)

    rows = cursor.fetchall()
    conn.close()
    return rows


# =========================================
# GET TASKS WHOSE TIME HAS COME
# =========================================
def get_due_tasks():
    init_db()
    now = datetime.now().isoformat()

    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute("""
        SELECT id, file_path, delete_at
        FROM deletion_tasks
        WHERE delete_at <= ? AND status='QUEUED'
    """, (now,))

    rows = cursor.fetchall()
    conn.close()
    return rows


# =========================================
# MARK FILE AS DELETED
# =========================================
def mark_deleted(task_id):
    init_db()

    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute("""
        UPDATE deletion_tasks
        SET status='DELETED'
        WHERE id=?
    """, (task_id,))

    conn.commit()
    conn.close()