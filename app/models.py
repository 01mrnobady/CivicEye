from datetime import datetime, timezone
from flask_login import UserMixin
from app import db


def utc_now():
    return datetime.now(timezone.utc)


class User(UserMixin, db.Model):
    __tablename__ = "users"

    id = db.Column(db.Integer, primary_key=True)
    full_name = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False, index=True)
    password_hash = db.Column(db.String(255), nullable=False)
    role = db.Column(db.String(20), nullable=False, default="CITIZEN")
    created_at = db.Column(
        db.DateTime(timezone=True),
        default=utc_now,
        nullable=False
    )

    complaints = db.relationship(
        "Complaint",
        backref="reporter",
        lazy=True,
        cascade="all, delete-orphan"
    )

    def __repr__(self):
        return f"<User {self.email}>"


class Complaint(db.Model):
    __tablename__ = "complaints"

    id = db.Column(db.Integer, primary_key=True)
    reference_no = db.Column(db.String(30), unique=True, nullable=False, index=True)
    category = db.Column(db.String(50), nullable=False)
    description = db.Column(db.Text, nullable=False)
    location = db.Column(db.String(200), nullable=False)
    image_filename = db.Column(db.String(255), nullable=True)
    status = db.Column(db.String(30), default="SUBMITTED", nullable=False)
    created_at = db.Column(
        db.DateTime(timezone=True),
        default=utc_now,
        nullable=False
    )

    user_id = db.Column(
        db.Integer,
        db.ForeignKey("users.id"),
        nullable=False,
        index=True
    )

    def __repr__(self):
        return f"<Complaint {self.reference_no}>"

    
class ComplaintRemark(db.Model):

    __tablename__ = "complaint_remarks"

    id = db.Column(db.Integer, primary_key=True)

    remark = db.Column(db.Text, nullable=False)

    created_at = db.Column(
        db.DateTime,
        default=datetime.utcnow,
        nullable=False
    )

    complaint_id = db.Column(
        db.Integer,
        db.ForeignKey("complaints.id"),
        nullable=False
    )

    admin_id = db.Column(
        db.Integer,
        db.ForeignKey("users.id"),
        nullable=False
    )

    admin = db.relationship(
        "User",
        backref="written_remarks"
    )
    complaint = db.relationship(
    "Complaint",
    backref=db.backref("remarks", lazy=True)
)
    
class ComplaintStatusHistory(db.Model):

    __tablename__ = "complaint_status_history"

    id = db.Column(db.Integer, primary_key=True)

    previous_status = db.Column(
        db.String(30),
        nullable=False
    )

    new_status = db.Column(
        db.String(30),
        nullable=False
    )

    created_at = db.Column(
        db.DateTime(timezone=True),
        default=utc_now,
        nullable=False
    )

    complaint_id = db.Column(
        db.Integer,
        db.ForeignKey("complaints.id"),
        nullable=False
    )

    admin_id = db.Column(
        db.Integer,
        db.ForeignKey("users.id"),
        nullable=False
    )

    admin = db.relationship(
        "User",
        backref="status_updates"
    )

    complaint = db.relationship(
        "Complaint",
        backref=db.backref("status_history", lazy=True)
    )

    def __repr__(self):
        return f"<ComplaintStatusHistory {self.id}>"


    def __repr__(self):
        return f"<ComplaintRemark {self.id}>"

