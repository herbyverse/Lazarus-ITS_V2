from flask import Flask
from database.schema import setup_database

app = Flask(__name__)

setup_database()

from routes.daily import daily_bp
app.register_blueprint(daily_bp)

if __name__ == "__main__":
    app.run(debug=True, host="127.0.0.1", port=5000)