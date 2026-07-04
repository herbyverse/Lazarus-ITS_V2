import shutil
from datetime import datetime
from pathlib import Path
from config import DB_PATH

BACKUP_DIR = Path("database/backups")

def backup_database():
    BACKUP_DIR.mkdir(parents=True, exist_ok=True)

    today = datetime.now().strftime("%Y-%m-%d")
    backup_name = f"lazarus_backup_{today}.db"
    backup_path = BACKUP_DIR / backup_name

    if not backup_path.exists():
        shutil.copy2(DB_PATH, backup_path)

    return backup_path