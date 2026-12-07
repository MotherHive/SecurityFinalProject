from flask_login import UserMixin
from extensions import db

class User(db.Model, UserMixin):
    __tablename__ = "users"

    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(20), unique=True, nullable=False)
    password = db.Column(db.String(80), nullable=False)
    role = db.Column(db.String(20), nullable=False)

    __table_args__ = (
        db.CheckConstraint(
            "role IN ('admin', 'warehouse_staff', 'manager')",
            name="check_user_role"
        ),
    )