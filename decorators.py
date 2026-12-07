from functools import wraps
from flask import abort
from flask_login import current_user, login_required

from database_connections import auth_engine
from models.users import User
from sqlalchemy import select
from sqlalchemy.orm import Session

def _get_user_role(user_id):
    with Session(auth_engine) as session:
        return session.scalar(
            select(User.role).where(User.id == int(user_id))
        )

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