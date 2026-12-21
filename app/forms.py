from flask_wtf.file import FileField, FileAllowed, FileSize
from wtforms import SelectField, TextAreaField
from wtforms.validators import Optional
from flask_wtf import FlaskForm
from wtforms import StringField, PasswordField, SubmitField
from wtforms.validators import (
    DataRequired,
    Email,
    Length,
    EqualTo
)


class RegistrationForm(FlaskForm):

    full_name = StringField(
        "Full Name",
        validators=[
            DataRequired(),
            Length(min=3, max=100)
        ]
    )

    email = StringField(
        "Email Address",
        validators=[
            DataRequired(),
            Email(),
            Length(max=120)
        ]
    )

    password = PasswordField(
        "Password",
        validators=[
            DataRequired(),
            Length(min=8, max=128)
        ]
    )

    confirm_password = PasswordField(
        "Confirm Password",
        validators=[
            DataRequired(),
            EqualTo("password", message="Passwords must match.")
        ]
    )

    submit = SubmitField("Create Account")


class LoginForm(FlaskForm):

    email = StringField(
        "Email Address",
        validators=[
            DataRequired(),
            Email()
        ]
    )

    password = PasswordField(
        "Password",
        validators=[DataRequired()]
    )

    submit = SubmitField("Login")



class ComplaintForm(FlaskForm):

    category = SelectField(
        "Problem Category",
        choices=[
            ("Potholes", "Potholes"),
            ("Garbage", "Garbage Accumulation"),
            ("Water Leakage", "Water Leakage"),
            ("Blocked Drains", "Blocked Drains"),
            ("Broken Streetlights", "Broken Streetlights"),
            ("Damaged Footpaths", "Damaged Footpaths"),
            ("Open Manholes", "Open Manholes"),
            ("Road Damage", "Road Damage"),
            ("Other", "Other")
        ],
        validators=[DataRequired()]
    )

    description = TextAreaField(
        "Describe the Problem",
        validators=[
            DataRequired(),
            Length(min=10, max=2000)
        ]
    )

    location = StringField(
        "Problem Location",
        validators=[
            DataRequired(),
            Length(min=5, max=200)
        ]
    )
    image = FileField(
    "Upload Problem Image (Optional)",
    validators=[
        FileAllowed(["jpg", "jpeg", "png"], "Only JPG and PNG images are allowed."),
        FileSize(max_size=5 * 1024 * 1024,
                 message="Image size must not exceed 5 MB.")
    ]
)

    submit = SubmitField("Submit Complaint")
