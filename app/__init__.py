from flask import Flask, render_template, redirect, url_for, flash
from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager, login_user, logout_user, login_required, current_user
from flask_wtf.csrf import CSRFProtect
from werkzeug.security import generate_password_hash, check_password_hash
from flask import (
    Flask, render_template, redirect, url_for, flash
)

from flask_sqlalchemy import SQLAlchemy

from flask_login import (
    LoginManager,
    login_user,
    logout_user,
    login_required,
    current_user
)

from flask_wtf.csrf import CSRFProtect

from werkzeug.security import (
    generate_password_hash,
    check_password_hash
)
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
    login_manager.login_message_category = "warning"

    from app.models import User

    @login_manager.user_loader
    def load_user(user_id):
        return User.query.get(int(user_id))

    @app.route("/")
    def home():
        return render_template("home.html")

    @app.route("/register", methods=["GET", "POST"])
    def register():
        from app.forms import RegistrationForm

        if current_user.is_authenticated:
            return redirect(url_for("home"))

        form = RegistrationForm()

        if form.validate_on_submit():
            email = form.email.data.strip().lower()
            existing_user = User.query.filter_by(email=email).first()

            if existing_user:
                flash("Email already registered.", "danger")
            else:
                new_user = User(
                    full_name=form.full_name.data.strip(),
                    email=email,
                    password_hash=generate_password_hash(form.password.data),
                    role="CITIZEN"
                )
                db.session.add(new_user)
                db.session.commit()

                flash("Registration successful!", "success")
                return redirect(url_for("login"))

        return render_template("register.html", form=form)

    @app.route("/login", methods=["GET", "POST"])
    def login():
        from app.forms import LoginForm

        if current_user.is_authenticated:
            return redirect(url_for("home"))

        form = LoginForm()

        if form.validate_on_submit():
            email = form.email.data.strip().lower()
            user = User.query.filter_by(email=email).first()

            if user and check_password_hash(user.password_hash, form.password.data):
                login_user(user)
                flash("Login successful!", "success")
                return redirect(url_for("dashboard"))

            flash("Invalid email or password.", "danger")

        return render_template("login.html", form=form)

    @app.route("/logout", methods=["POST"])
    @login_required
    def logout():
        logout_user()
        flash("Logged out successfully.", "success")
        return redirect(url_for("home"))

    @app.route("/dashboard")
    @login_required
    def dashboard():
        return render_template("dashboard.html", user=current_user)

    with app.app_context():
        db.create_all()

    return app
