def validate_daily_log(form):
    errors = []

    date = form.get("date", "").strip()
    energy = form.get("energy", "").strip()
    mood = form.get("mood", "").strip()
    stomach = form.get("stomach", "").strip()

    if not date:
        errors.append("Date is required.")

    for field_name, value in [
        ("Energy", energy),
        ("Mood", mood),
        ("Stomach", stomach)
    ]:
        if not value:
            errors.append(f"{field_name} is required.")
        else:
            try:
                number = int(value)
                if number < 1 or number > 10:
                    errors.append(f"{field_name} must be between 1 and 10.")
            except ValueError:
                errors.append(f"{field_name} must be a number.")

    return errors