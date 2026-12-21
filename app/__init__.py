
import secrets
import os
import uuid

from flask import (
    Flask,
    render_template,
    redirect,
    url_for,
    flash,
    current_app,
    abort,
    request
)

from flask_sqlalchemy import SQLAlchemy
from flask_login import (
    LoginManager,
    login_user,
    logout_user,
    login_required,
    current_user
)
from flask import send_from_directory
from flask_wtf.csrf import CSRFProtect
from werkzeug.security import generate_password_hash, check_password_hash
from werkzeug.utils import secure_filename
from PIL import Image


db = SQLAlchemy()
login_manager = LoginManager()
csrf = CSRFProtect()


# SECURE COMPLAINT IMAGE STORAGE
def save_complaint_image(file):

    if not file or not file.filename:
        return None

    original_name = secure_filename(file.filename)

    if "." not in original_name:
        raise ValueError("Invalid image filename.")

    extension = original_name.rsplit(".", 1)[1].lower()

    if extension not in {"jpg", "jpeg", "png"}:
        raise ValueError("Only JPG, JPEG and PNG images are allowed.")

    upload_folder = current_app.config["UPLOAD_FOLDER"]
    os.makedirs(upload_folder, exist_ok=True)

    filename = f"{uuid.uuid4().hex}.{extension}"
    file_path = os.path.join(upload_folder, filename)

    try:
        file.stream.seek(0)

        with Image.open(file.stream) as image:

            if image.format not in {"JPEG", "PNG"}:
                raise ValueError("Invalid image format.")

            image.verify()

        file.stream.seek(0)
        file.save(file_path)

        return filename

    except Exception:
        if os.path.exists(file_path):
            os.remove(file_path)

        raise ValueError("The uploaded file is not a valid image.")


def create_app():

    app = Flask(__name__)

    app.config.from_object("app.config.Config")

    db.init_app(app)
    login_manager.init_app(app)
    csrf.init_app(app)

    login_manager.login_view = "login"
    login_manager.login_message_category = "warning"

    from app.models import User, Complaint

    @login_manager.user_loader
    def load_user(user_id):
        return db.session.get(User, int(user_id))

    # HOME PAGE
    @app.route("/")
    def home():
        return render_template("home.html")

    # REGISTRATION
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

    # LOGIN
    @app.route("/login", methods=["GET", "POST"])
    def login():

        from app.forms import LoginForm

        if current_user.is_authenticated:
            return redirect(url_for("home"))

        form = LoginForm()

        if form.validate_on_submit():

            email = form.email.data.strip().lower()

            user = User.query.filter_by(email=email).first()

            if user and check_password_hash(
                user.password_hash,
                form.password.data
            ):

                login_user(user)

                flash("Login successful!", "success")

                return redirect(url_for("dashboard"))

            flash("Invalid email or password.", "danger")

        return render_template("login.html", form=form)

    # LOGOUT
    @app.route("/logout", methods=["POST"])
    @login_required
    def logout():

        logout_user()

        flash("Logged out successfully.", "success")

        return redirect(url_for("home"))

    # CITIZEN DASHBOARD
    @app.route("/dashboard")
    @login_required
    def dashboard():

        complaints = (
            Complaint.query
            .filter_by(user_id=current_user.id)
            .order_by(Complaint.created_at.desc())
            .all()
        )

        return render_template(
            "dashboard.html",
            user=current_user,
            complaints=complaints
        )
        # ADMIN DASHBOARD
    @app.route("/admin/dashboard")
    @login_required
    def admin_dashboard():

        # Only administrators can access this page
        if current_user.role != "ADMIN":
            abort(403)

        complaints = (
            Complaint.query
            .order_by(Complaint.created_at.desc())
            .all()
        )

        total_complaints = Complaint.query.count()

        submitted_count = Complaint.query.filter_by(
            status="SUBMITTED"
        ).count()

        in_progress_count = Complaint.query.filter_by(
            status="IN_PROGRESS"
        ).count()

        resolved_count = Complaint.query.filter_by(
            status="RESOLVED"
        ).count()

        return render_template(
            "admin_dashboard.html",
            complaints=complaints,
            total_complaints=total_complaints,
            submitted_count=submitted_count,
            in_progress_count=in_progress_count,
            resolved_count=resolved_count
        )
    
    # UPDATE COMPLAINT STATUS
    @app.route(
        "/admin/update-status/<int:complaint_id>",
        methods=["POST"]
    )
    @login_required
    def update_complaint_status(complaint_id):

        # Only administrators can update complaint status
        if current_user.role != "ADMIN":
            abort(403)

        complaint = db.session.get(Complaint, complaint_id)

        if complaint is None:
            abort(404)

        new_status = request.form.get("status", "").strip()

        allowed_statuses = {
            "SUBMITTED",
            "IN_PROGRESS",
            "RESOLVED"
        }

        if new_status not in allowed_statuses:
            flash("Invalid complaint status.", "danger")
            return redirect(url_for("admin_dashboard"))

        complaint.status = new_status

        db.session.commit()

        flash(
            f"Complaint {complaint.reference_no} updated successfully.",
            "success"
        )

        return redirect(url_for("admin_dashboard"))


    # SUBMIT COMPLAINT WITH IMAGE
    @app.route("/report", methods=["GET", "POST"])
    @login_required
    def report():

        from app.forms import ComplaintForm

        form = ComplaintForm()

        if form.validate_on_submit():

            reference = "CE-" + secrets.token_hex(4).upper()

            image_filename = None

            try:

                if form.image.data:
                    image_filename = save_complaint_image(form.image.data)

                new_complaint = Complaint(
                    reference_no=reference,
                    category=form.category.data,
                    description=form.description.data.strip(),
                    location=form.location.data.strip(),
                    image_filename=image_filename,
                    user_id=current_user.id
                )

                db.session.add(new_complaint)
                db.session.commit()

                flash(
                    f"Your complaint has been registered successfully! "
                    f"Your Reference Number is: {reference}",
                    "success"
                )

                return redirect(url_for("dashboard"))

            except ValueError as error:

                db.session.rollback()

                if image_filename:
                    file_path = os.path.join(
                        current_app.config["UPLOAD_FOLDER"],
                        image_filename
                    )

                    if os.path.exists(file_path):
                        os.remove(file_path)

                flash(str(error), "danger")

            except Exception:

                db.session.rollback()

                if image_filename:
                    file_path = os.path.join(
                        current_app.config["UPLOAD_FOLDER"],
                        image_filename
                    )

                    if os.path.exists(file_path):
                        os.remove(file_path)

                app.logger.exception("Complaint submission failed.")

                flash(
                    "Something went wrong while submitting your complaint. Please try again.",
                    "danger"
                )

        return render_template("report.html", form=form)

    
    # VIEW COMPLAINT IMAGE
    @app.route("/complaint-image/<int:complaint_id>")
    @login_required
    def complaint_image(complaint_id):

        complaint = db.session.get(Complaint, complaint_id)

        if complaint is None or not complaint.image_filename:
            return "Image not found", 404

        if current_user.role != "ADMIN" and complaint.user_id != current_user.id:
            return "Access denied", 403

        return send_from_directory(
            current_app.config["UPLOAD_FOLDER"],
            complaint.image_filename
        )

    # CREATE DATABASE TABLES
    with app.app_context():
        db.create_all()

    return app
