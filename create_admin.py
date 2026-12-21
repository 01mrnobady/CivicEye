
from getpass import getpass

from app import create_app, db
from app.models import User
from werkzeug.security import generate_password_hash


app = create_app()

with app.app_context():

    print("\n===== CIVICEYE ADMIN ACCOUNT SETUP =====\n")

    full_name = input("Enter admin full name: ").strip()
    email = input("Enter admin email: ").strip().lower()

    if not full_name or not email:
        print("Name and email are required.")
        raise SystemExit

    existing_user = User.query.filter_by(email=email).first()

    if existing_user:
        print("An account with this email already exists.")
        print("Please use a different email address.")
        raise SystemExit

    password = getpass("Enter admin password: ")
    confirm_password = getpass("Confirm admin password: ")

    if len(password) < 12:
        print("Password must contain at least 12 characters.")
        raise SystemExit

    if password != confirm_password:
        print("Passwords do not match.")
        raise SystemExit

    admin = User(
        full_name=full_name,
        email=email,
        password_hash=generate_password_hash(password),
        role="ADMIN"
    )

    db.session.add(admin)
    db.session.commit()

    print("\nAdmin account created successfully!")
    print("Email:", email)
    print("Role: ADMIN")
