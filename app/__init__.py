from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager
from flask_wtf.csrf import CSRFProtect

db = SQLAlchemy()
login_manager = LoginManager()
csrf = CSRFProtect()


def create_app():
    app = Flask(__name__)

    app.config.from_object("app.config.Config")

    db.init_app(app)
    login_manager.init_app(app)
    csrf.init_app(app)

    login_manager.login_view = "login"

    @app.route("/")
    def home():
        return """
        <h1>Welcome to CivicEye</h1>
        <p>AI-Powered Civic Problem Detection & Tracking System</p>
        <p>Your city. Your voice. Your CivicEye.</p>
        """

    return app