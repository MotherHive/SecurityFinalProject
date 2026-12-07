from functools import wraps
from flask import abort
from flask_login import current_user, login_required
from sqlalchemy import text
from database_connections import auth_engine

def _get_user_role(user_id):
    query = text("SELECT role FROM users WHERE id = :user_id")
    with auth_engine.connect() as conn:
        row = conn.execute(query, {"user_id": user_id}).mappings().first()
    return row["role"] if row else None

def roles_required(*roles):
    def wrapper(fn):
        @wraps(fn)
        @login_required
        def decorated_view(*args, **kwargs):
            role = _get_user_role(current_user.get_id())
            if role is None or role not in roles:
                abort(403)
            return fn(*args, **kwargs)
        return decorated_view
    return wrapper