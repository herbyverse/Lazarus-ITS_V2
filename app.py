from flask import Flask
from database.schema import setup_database

app = Flask(__name__)

setup_database()

from routes.daily import daily_bp
app.register_blueprint(daily_bp)

from routes.export import export_bp
app.register_blueprint(export_bp)

if __name__ == "__main__":
    app.run(
    host="0.0.0.0",
    port=5000,
    debug=False
)