GOALS:
If you're reading this, I'm going to take the chance to learn a few things with this project.
1. Full security testing and knowledge of my application. (Something, I'm not super well-versed in. I have the fundamentals.)
2. Proper Git workflow including no lazy messages and branches. 

STACK:
This project uses the suggested Python Flask stack.

DISCLAIMER:
There are some unimplemented pages including for user creation. I ran out of time. All requirements are met though.
User creation can be perfomed directly through the database outside of the application instead only. 
It's also not very pretty (no CSS).


TODO CHECKLIST:
- [x] 3-5 related tables including users table
- [x] At least one table with restricted access only certain roles can change
- [x] Fun with this part
- [x] At least one user-input feature, output page, db writing
- [x] Using SQLAlchemy query to avoid SQL Injection Attacks
- [x] Input validation (order status)
- [x] Output encoding
- [x] No hardcoded credentials (besides test seed scripts)
- [x] Github repository secret for database password with GitHub Actions
- [x] Authentication that handles password safely (bcrypt hashing)
- [x] Safe error handling that does not reveal infrastructure (including password errors)
- [x] No direct database exposure
- [x] Admin locked account creation
- [ ] Enforce NIST SP 800-63B and input validation for password/username
- [x] Authentication logging
- [x] Access control layer with multiple enforced roles (ADMIN, WAREHOUSE_STAFF, MANAGER)
- [x] Principle of least privilege


- [x] Logout button
- [x] env.example and env error handling
- [x] Database population for USERS, PRODUCTS, ORDERS, ORDERS_ITEMS
- [x] Order viewing and editing
- [x] User table permissions and implementation
- [x] Database setup scripts

NIST SP 800-63B:
- [x] passwords between 15 and 64 characters
- [x] accept all printing ASCII, space character, and Unicode characters

Passwords are normalized to Unicode NFC before length validation and hashing.
Spaces are preserved. Flask-Bcrypt uses `BCRYPT_HANDLE_LONG_PASSWORDS=True`
to hash the full UTF-8 password with SHA-256 before bcrypt, supporting up to
64 Unicode code points without truncation. These controls alone do not establish
full NIST SP 800-63B compliance.

The demo seed hashes use this configuration. Older hashes, including previously
created admin accounts, must be migrated or reset before those accounts can log
in. Changing `database/seed.sql` does not update an existing database; do not rerun
the entire seed against populated tables. After migrating or resetting existing
accounts, keep this hashing configuration enabled.

Create the first admin with `python -m scripts.bootstrap` from the project root.
Run password checks with `python -m unittest discover -s tests`.

TESTING (Logs/Screenshots)
- [ ] Testing with sqlmap and OWASP ZAP
- [ ] GitLeaks
- [ ] Bandit
- [ ] One SQL injection attempt
- [ ] One auth test for a failed login with generic error
- [ ] One privilege escalation attempt
- [ ] Verification the database account is restricted (action outside privileges)

README
- [ ] Start-up instructions
- [x] Required software and versions
- [ ] Setup scripts
- [ ] Env setting
- [ ] Application start
- [x] requirements.txt confirmed
- [ ] AI chat logs and reflection 


BONUS
- [x] CSRF Protection
- [x] Segregation of duties
- [x] Session hardening

OTHER SOURCES:
https://www.youtube.com/watch?v=71EU8gnZqZQ
https://www.youtube.com/watch?v=ACJk_9rTM1A


ROLES & PERMISSIONS:
ADMIN -> User creation, User deletion, Role changes, View orders
WAREHOUSE STAFF -> Change low-level order status, View orders
MANAGER -> Change all order status (including confirm), view orders

| Username | Role | Password |
| --- | --- | --- |
| alex | Warehouse Staff | GroceryDemo-2026! |
| sam | Warehouse Staff | GroceryDemo-2026! |
| jordan | Manager | GroceryDemo-2026! |
