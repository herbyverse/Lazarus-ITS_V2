import csv
from pathlib import Path
from services.database import get_connection

EXPORT_DIR = Path("exports")

def export_daily_logs_to_csv():
    EXPORT_DIR.mkdir(parents=True, exist_ok=True)

    export_path = EXPORT_DIR / "daily_logs_export.csv"

    conn = get_connection()
    logs = conn.execute("""
        SELECT id, date, energy, mood, stomach, food, notes
        FROM daily_logs
        ORDER BY date DESC, id DESC
    """).fetchall()
    conn.close()

    with open(export_path, "w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)

        writer.writerow([
            "id",
            "date",
            "energy",
            "mood",
            "stomach",
            "food",
            "notes"
        ])

        for log in logs:
            writer.writerow([
                log["id"],
                log["date"],
                log["energy"],
                log["mood"],
                log["stomach"],
                log["food"],
                log["notes"]
            ])

    return export_path