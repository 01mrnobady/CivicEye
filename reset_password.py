
from getpass import getpass

from app import create_app, db
from app.models import User
from werkzeug.security import generate_password_hash

app = create_app()

with app.app_context():

    email = input("Enter your citizen email: ").strip().lower()

    user = User.query.filter_by(email=email).first()

    if not user:
        print("No account found with this email.")
        raise SystemExit

    if user.role != "CITIZEN":
        print("This account is not a citizen account.")
        raise SystemExit

    new_password = getpass("Enter your new password: ")
    confirm_password = getpass("Confirm your new password: ")

    if len(new_password) < 8:
        print("Password must contain at least 8 characters.")
        raise SystemExit

    if new_password != confirm_password:
        print("Passwords do not match.")
        raise SystemExit

    user.password_hash = generate_password_hash(new_password)

    db.session.commit()

    print("\nCitizen password reset successfully!")
