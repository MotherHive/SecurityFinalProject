from flask_wtf import FlaskForm
from wtforms import StringField, PasswordField, SubmitField
from wtforms.validators import InputRequired, Length, ValidationError
from models.users import User
from unicodedata import normalize
from security.blocklist import BLOCKED_PASSWORDS
from database_connections import auth_engine
from sqlalchemy import select
from sqlalchemy.orm import Session


def normalize_password(form, field):
    field.data = normalize("NFC", field.data)


class RegisterForm(FlaskForm):
    username = StringField(validators=[InputRequired(), Length(min=3, max=20)], render_kw={"placeholder": "Username"})

    password = PasswordField(validators=[InputRequired(), normalize_password, Length(min=15, max=64, message="Password must be between 15 and 64 characters.")], render_kw={"placeholder": "Password", "minlength": False, "maxlength": False})

    submit = SubmitField("Register")

    def validate_password(self, password):
        if password.data in BLOCKED_PASSWORDS:
            raise ValidationError(
                "This password is commonly used. Choose a different password."
            )

    def validate_username(self, username):
        with Session(auth_engine) as db_session:
            existing_user_username = db_session.scalar(
                select(User).where(User.username == username.data)
            )

        if existing_user_username:
            raise ValidationError(
                "Username already exists. Choose a different one."
            )


class LoginForm(FlaskForm):
    username = StringField(validators=[InputRequired(), Length(min=3, max=20)], render_kw={"placeholder": "Username"})

    password = PasswordField(validators=[InputRequired(), normalize_password, Length(min=15, max=64, message="Password must be between 15 and 64 characters.")], render_kw={"placeholder": "Password", "minlength": False, "maxlength": False})

    submit = SubmitField("Login")
