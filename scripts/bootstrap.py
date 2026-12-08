import getpass
import sys
from models.users import User
from app import app, bcrypt
from database_connections import admin_engine
from unicodedata import normalize
from security.blocklist import BLOCKED_PASSWORDS
from sqlalchemy import select
from sqlalchemy.orm import Session

def bootstrap_admin():
    with app.app_context(), Session(admin_engine) as db_session:
        existing_admin = db_session.scalar(select(User).where(User.role == "admin"))
        if existing_admin:
            print(f"Admin account '{existing_admin.username}' already exists.")
            sys.exit(1)

        username = input("USERNAME:").strip()

        if db_session.scalar(select(User).where(User.username == username)):
            print(f"Username {username} is already taken.")
            sys.exit(1)

        password = getpass.getpass("PASSWORD:")
        confirmed_password = getpass.getpass("PASSWORD (CONFIRM):")

        if not password or not confirmed_password:
            print("Password was empty.")
            sys.exit(1)

        password = normalize("NFC", password)
        confirmed_password = normalize("NFC", confirmed_password)

        if password != confirmed_password:
            print("Password was empty or did not match confirmation.")
            sys.exit(1)

        if not 15 <= len(password) <= 64:
            print("Password must be between 15 and 64 characters.")
            sys.exit(1)

        if password in BLOCKED_PASSWORDS:
            print("This password is commonly used. Choose a different password.")
            sys.exit(1)

        hashed_password = bcrypt.generate_password_hash(password).decode("utf-8")

        admin = User(username=username, password=hashed_password, role="admin")

        db_session.add(admin)
        db_session.commit()
        print(f"SUCCESSFULLY CREATED ADMIN: {username}.")

if __name__ == "__main__":
    bootstrap_admin()