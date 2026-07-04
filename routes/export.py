from flask import Blueprint, send_file
from services.export import export_daily_logs_to_csv

export_bp = Blueprint("export", __name__)

@export_bp.route("/export/daily-logs")
def export_daily_logs():
    export_path = export_daily_logs_to_csv()
    return send_file(export_path, as_attachment=True)