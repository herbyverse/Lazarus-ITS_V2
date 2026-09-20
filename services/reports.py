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

def get_recent_logs():
    conn = get_connection()
    rows = conn.execute(
        "SELECT id, date FROM daily_logs ORDER BY date DESC, id DESC LIMIT 5"
    ).fetchall()
    conn.close()
    return rows

def get_log_by_id(log_id):
    conn = get_connection()
    log = conn.execute(
        "SELECT * FROM daily_logs WHERE id = ?",
        (log_id,)
    ).fetchone()
    conn.close()
    return log

def get_log_history(limit=10, offset=0):
    conn = get_connection()
    logs = conn.execute(
        """
        SELECT id, date
        FROM daily_logs
        ORDER BY date DESC, id DESC
        LIMIT ? OFFSET ?
        """,
        (limit, offset)
    ).fetchall()
    conn.close()
    return logs