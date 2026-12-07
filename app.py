from flask import Flask, redirect, url_for, render_template
from flask_bcrypt import Bcrypt
from flask_login import login_user, login_required, logout_user
from models.users import User
from models.orders import Order
from models.orders_items import OrderItem
from models.products import Product
from forms import LoginForm, RegisterForm
from decorators import roles_required

from extensions import db, login_manager
from dotenv import load_dotenv
import os

load_dotenv()

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = os.getenv("AUTH_DATABASE_UR")
app.config['SECRET_KEY'] = os.getenv("SECRET_KEY")

db.init_app(app)
login_manager.init_app(app)
bcrypt = Bcrypt(app)

@login_manager.user_loader
def load_user(user_id):
    return db.session.get(User, int(user_id))

@app.route('/')
def home():
    return render_template("index.html")

@app.route('/login', methods=["GET", "POST"])
def login():
    form = LoginForm()

    if form.validate_on_submit():
        user = User.query.filter_by(username=form.username.data).first()
        if user:
            if bcrypt.check_password_hash(user.password, form.password.data):
                login_user(user)
                return redirect(url_for("dashboard"))

    return render_template("login.html", form=form)

@app.route('/logout', methods=["GET", "POST"])
@login_required
def logout():
    logout_user()
    return redirect(url_for("login"))


@app.route("/dashboard", methods=["GET", "POST"])
@login_required
def dashboard():
    return render_template("dashboard.html")

@app.route('/register', methods=["GET", "POST"])
@roles_required("admin")
def register():
    form = RegisterForm()

    if form.validate_on_submit():
        hashed_password = bcrypt.generate_password_hash(form.password.data).decode("utf-8")
        new_user = User(username=form.username.data, password=hashed_password)
        db.session.add(new_user)
        db.session.commit()

    return render_template("register.html", form=form)

if __name__ == '__main__':
    app.run(debug=True)