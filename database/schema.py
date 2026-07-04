import sqlite3
from config import DB_PATH

def setup_database():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute("""CREATE TABLE IF NOT EXISTS daily_logs (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    date TEXT NOT NULL,
    energy INTEGER,
    mood INTEGER,
    stomach INTEGER,
    food TEXT,
    notes TEXT
    )""")

    conn.commit()
    conn.close()