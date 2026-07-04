from services.database import get_connection
from database.backup import backup_database

def add_log(date, energy, mood, stomach, food, notes):
    conn = get_connection()
    conn.execute("""
        INSERT INTO daily_logs (date, energy, mood, stomach, food, notes)
        VALUES (?, ?, ?, ?, ?, ?)
        """, (date, energy, mood, stomach, food, notes))

    conn.commit()
    conn.close()

    backup_database()

def get_all_logs():
    conn = get_connection()
    rows = conn.execute("SELECT * FROM daily_logs ORDER BY date DESC, id DESC").fetchall()
    conn.close()
    return rows