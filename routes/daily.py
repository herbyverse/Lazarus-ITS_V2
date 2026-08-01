from flask import Blueprint, render_template, request, redirect
from services.reports import add_log, get_all_logs
from services.validation import validate_daily_log
from database.backup import backup_database

daily_bp = Blueprint("daily", __name__)

@daily_bp.route("/", methods=["GET"])
def home():
    logs = get_all_logs()
    return render_template("home.html", logs=logs)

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