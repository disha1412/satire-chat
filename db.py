# db.py
import sqlite3
from datetime import datetime
from typing import List, Tuple

DB_PATH = "conversations.db"

def init_db():
    conn = sqlite3.connect(DB_PATH, check_same_thread=False)
    cur = conn.cursor()
    cur.execute("""
    CREATE TABLE IF NOT EXISTS messages (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        role TEXT NOT NULL,   -- 'user' or 'assistant' or 'system'
        content TEXT NOT NULL,
        meta TEXT,
        created_at TEXT NOT NULL
    )
    """)
    conn.commit()
    return conn

def save_message(conn, role: str, content: str, meta: str = None):
    cur = conn.cursor()
    cur.execute(
        "INSERT INTO messages (role, content, meta, created_at) VALUES (?, ?, ?, ?)",
        (role, content, meta or "", datetime.utcnow().isoformat() + "Z")
    )
    conn.commit()
    return cur.lastrowid

def fetch_messages(conn, limit: int = 200) -> List[Tuple]:
    cur = conn.cursor()
    cur.execute("SELECT id, role, content, meta, created_at FROM messages ORDER BY id ASC LIMIT ?", (limit,))
    return cur.fetchall()

def fetch_unread(conn, last_id: int):
    cur = conn.cursor()
    cur.execute("SELECT id, role, content, meta, created_at FROM messages WHERE id > ? ORDER BY id ASC", (last_id,))
    return cur.fetchall()
