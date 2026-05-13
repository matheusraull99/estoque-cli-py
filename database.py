import sqlite3
from pathlib import Path

DB_FILE = "estoque.db"

def connect():
    conn = sqlite3.connect(DB_FILE)
    conn.row_factory = sqlite3.Row
    conn.execute("""CREATE TABLE IF NOT EXISTS produtos (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        nome TEXT NOT NULL UNIQUE,
        quantidade INTEGER DEFAULT 0,
        preco REAL NOT NULL,
        categoria TEXT DEFAULT 'Geral'
    )""")
    conn.commit()
    return conn
