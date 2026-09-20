from flask import Blueprint, render_template, request, redirect
from services.reports import add_log, get_all_logs, get_recent_logs, get_log_by_id, get_log_history
from services.validation import validate_daily_log
from database.backup import backup_database

daily_bp = Blueprint("daily", __name__)

@daily_bp.route("/", methods=["GET"])
def home():
    return render_template("home.html")

@daily_bp.route("/daily", methods=["GET", "POST"])
def daily():
    if request.method == "POST":
        errors = validate_daily_log(request.form)

        if errors:
            return render_template(
                "daily.html",
                errors=errors,
                form=request.form
            )

        add_log(
            date=request.form.get("date"),
            energy=request.form.get("energy"),
            mood=request.form.get("mood"),
            stomach=request.form.get("stomach"),
            food=request.form.get("food"),
            notes=request.form.get("notes")
        )

        backup_database()

        return redirect("/")

    return render_template("daily.html", errors=[], form={})

@daily_bp.route("/recent", methods=["GET"])
def recent_entries():
    logs = get_recent_logs()
    return render_template("recent.html", logs=logs)

@daily_bp.route("/entry/<int:log_id>", methods=["GET"])
def view_entry(log_id):
    log = get_log_by_id(log_id)

    if log is None:
        return "Entry not found", 404

    return render_template("entry.html", log=log)

@daily_bp.route("/history", methods=["GET"])
def history():
    page = request.args.get("page", default=1, type=int)
    page = max(page, 1)

    per_page = 10
    logs = get_log_history(
        limit=per_page,
        offset=(page - 1) * per_page
    )

    return render_template("history.html", logs=logs, page=page)