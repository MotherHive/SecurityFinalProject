from dotenv import load_dotenv
import os

load_dotenv()

from flask import Flask, redirect, url_for, render_template, request, abort, flash, session
from flask_bcrypt import Bcrypt
from flask_login import login_user, login_required, logout_user, current_user
from flask_wtf.csrf import CSRFProtect
from models.users import User
from models.orders import Order
from models.orders_items import OrderItem
from models.products import Product
from forms import LoginForm, RegisterForm
from decorators import roles_required
from database_connections import auth_engine, manager_engine, admin_engine, warehouse_engine
from extensions import login_manager
from sqlalchemy import select
from sqlalchemy.orm import Session, selectinload
from werkzeug.serving import WSGIRequestHandler
from datetime import timedelta
from auth_logging import (
    log_login_success,
    log_login_failure,
    log_logout,
    log_access_denied,
)

app = Flask(__name__)
app.config.update(
    SECRET_KEY=os.getenv("SECRET_KEY"),
    SESSION_COOKIE_HTTPONLY=True,
    SESSION_COOKIE_SAMESITE="Lax", 
    SESSION_COOKIE_SECURE=True,
    PERMANENT_SESSION_LIFETIME=timedelta(minutes=30),
    BCRYPT_HANDLE_LONG_PASSWORDS=True,
)

login_manager.init_app(app)
login_manager.session_protection = "strong"
login_manager.login_view = "login"
bcrypt = Bcrypt(app)

csrf = CSRFProtect(app)

WSGIRequestHandler.server_version = "Server"
WSGIRequestHandler.sys_version = ""

# These should fix the OWASP warnings (I hope)
@app.after_request
def add_security_headers(response):
    response.headers["Content-Security-Policy"] = (
        "default-src 'self'; object-src 'none'; base-uri 'self'; "
        "frame-ancestors 'none'; form-action 'self'"
    )
    response.headers["X-Frame-Options"] = "DENY"
    response.headers["X-Content-Type-Options"] = "nosniff"
    if request.is_secure:
        response.headers["Strict-Transport-Security"] = "max-age=31536000"
    return response

@app.errorhandler(429)
def too_many_requests(error):
    return "Too many failed login attempts. Contact an administrator to reset your password.", 429

ROLE_ENGINES = {
    "admin": admin_engine,
    "manager": manager_engine,
    "warehouse_staff": warehouse_engine,
}

def get_role_engine():
    engine = ROLE_ENGINES.get(current_user.role)
    if not engine:
        raise PermissionError(f"No database engine configured for role: {current_user.role}")
    return engine

@app.before_request
def make_session_permanent():
    session.permanent = True

@login_manager.user_loader
def load_user(user_id):
    with Session(auth_engine) as session:
        return session.get(User, int(user_id))

@app.route('/')
def home():
    return render_template("index.html")

@app.route('/login', methods=["GET", "POST"])
def login():
    form = LoginForm()

    if form.validate_on_submit():
        with Session(auth_engine) as db_session:
            user = db_session.scalar(
                select(User).where(User.username == form.username.data).with_for_update()
            )
            if user and user.failed_login_attempts >= 100:
                abort(429)

            if user and bcrypt.check_password_hash(user.password, form.password.data):
                user.failed_login_attempts = 0
                db_session.commit()
                session.clear()
                login_user(user)
                log_login_success(user.username, request.remote_addr)
                if current_user.role == "admin":
                    return redirect(url_for("users"))
                else: 
                    return redirect(url_for("orders"))

            if user:
                user.failed_login_attempts += 1
                db_session.commit()

        log_login_failure(form.username.data, request.remote_addr)
        flash("Invalid username or password.")

    return render_template("login.html", form=form)

@app.route('/logout', methods=["GET", "POST"])
@login_required
def logout():
    log_logout(current_user.username, request.remote_addr)
    logout_user()
    session.clear()
    return redirect(url_for("login"))


@app.route("/orders", methods=["GET", "POST"])
@login_required
def orders():
    engine = get_role_engine()

    if request.method == "POST":
        with Session(engine) as db_session:
            order = db_session.get(Order, int(request.form["order_id"]))
            if not order:
                abort(404)

            try:
                if "approve" in request.form:
                    if current_user.role != "manager":
                        log_access_denied(current_user.username, request.remote_addr)
                        abort(403)
                    order.approved = True

                elif "status" in request.form:
                    if current_user.role != "warehouse_staff":
                        log_access_denied(current_user.username, request.remote_addr)
                        abort(403)
                    order.status = request.form["status"]

                else:
                    abort(400)

                db_session.commit()
            except ValueError as e:
                db_session.rollback()
                flash(str(e))

        return redirect(url_for("orders"))

    with Session(engine) as db_session:
        all_orders = db_session.scalars(
            select(Order)
            .options(selectinload(Order.items).selectinload(OrderItem.product))
            .order_by(Order.created_at.desc())
        ).all()

    return render_template("orders.html", orders=all_orders)

@app.route("/users", methods=["GET", "POST"])
@roles_required("admin")
@login_required
def users():
    return render_template("users.html")

@app.route('/register', methods=["GET", "POST"])
@roles_required("admin")
def register():
    form = RegisterForm()

    if form.validate_on_submit():
        hashed_password = bcrypt.generate_password_hash(form.password.data).decode("utf-8")
        new_user = User(username=form.username.data, password=hashed_password)
        
        with Session(admin_engine) as db_session:
            db_session.add(new_user)
            db_session.commit()
            
        return redirect(url_for("users"))

    return render_template("register.html", form=form)

if __name__ == '__main__':
    app.run(debug=True, ssl_context="adhoc")
