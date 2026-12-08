## GOALS:
If you're reading this, I'm going to take the chance to learn a few things with this project.
1. Full security testing and knowledge of my application. (Something, I'm not super well-versed in. I have the fundamentals.)
2. Proper Git workflow including no lazy messages and branches. 

## STACK:
This project uses the suggested Python Flask stack.

### DISCLAIMER:
There are some unimplemented pages including for user creation. I ran out of time. All requirements are met though.
User creation can be perfomed directly through the database outside of the application instead only. 
It's also not very pretty (no CSS).


## TODO CHECKLIST:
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
- [x] Enforce NIST SP 800-63B and input validation for password/username
- [x] Authentication logging
- [x] Access control layer with multiple enforced roles (ADMIN, WAREHOUSE_STAFF, MANAGER)
- [x] Principle of least privilege


- [x] Logout button
- [x] env.example and env error handling
- [x] Database population for USERS, PRODUCTS, ORDERS, ORDERS_ITEMS
- [x] Order viewing and editing
- [x] User table permissions and implementation
- [x] Database setup scripts

### ROLES & PERMISSIONS:
* ADMIN -> User creation, User deletion, Role changes, View orders
* WAREHOUSE STAFF -> Change low-level order status, View orders
* MANAGER -> Change all order status (including confirm), view orders

### NIST SP 800-63B:
- [x] passwords between 15 and 64 characters
- [x] accept all printing ASCII, space character, and Unicode characters
- [x] Secure transfer
- [x] rate limiting
- [x] blocklist

### TESTING (Logs/Screenshots)
- [ ] Testing with sqlmap and OWASP ZAP
- [ ] GitLeaks
- [ ] Bandit
- [ ] One SQL injection attempt
- [ ] One auth test for a failed login with generic error
- [ ] One privilege escalation attempt
- [ ] Verification the database account is restricted (action outside privileges)

### README
- [x] Start-up instructions
- [x] Required software and versions
- [x] Setup scripts
- [x] Env setting
- [x] Application start
- [x] requirements.txt confirmed
- [ ] AI chat logs and reflection 


### BONUS
- [x] CSRF Protection
- [x] Segregation of duties
- [x] Session hardening


## OTHER SOURCES:
https://www.youtube.com/watch?v=71EU8gnZqZQ
https://www.youtube.com/watch?v=ACJk_9rTM1A





# Start-up instructions

These commands were made for CachyOS/Arch, if you're using another operating system, some of them will be different.

## Prequisites
* Python
* pip/venv
* PostgresSQL server/client tools
* Git
* mkcert

## Project Initialization

```bash
git clone https://github.com/MotherHive/SecurityFinalProject.git
cd SecurityFinalProject

python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

## Setup Postgres
```bash
sudo -iu postgres initdb \
  -D /var/lib/postgres/data \
  --encoding=UTF8 \
  --locale=C.UTF-8 \
  --auth-local=peer \
  --auth-host=scram-sha-256 \
  --pwprompt

  sudo systemctl enable --now postgresql
```

## Setting the env

Copy .env.example to .env
Replace placeholders with real connection details and a random SECRET_KEY.

## Create the database
```bash
createdb -h 127.0.0.1 -U postgres -W security_final

python -m database.init_db

psql -h 127.0.0.1 -U postgres -d security_final -W \
  -v ON_ERROR_STOP=1 -1 -f database/roles.sql

psql -h 127.0.0.1 -U postgres -d security_final -W \
  -v ON_ERROR_STOP=1 -f database/seed.sql
```

### Set the passwords:
Passwords have to match the configured ENV passwords.
```bash
psql -h 127.0.0.1 -U postgres -d security_final -W
```

Make sure to write these down for the env.
```text
\password auth_app
\password warehouse_app
\password admin_app
\password manager_app
\q
```

## Getting a certificate

Run from the project directory

```bash
mkcert -install
mkdir -p certs

mkcert -cert-file certs/localhost.pem \
  -key-file certs/localhost-key.pem \
  localhost 127.0.0.1 ::1

printf '\n/certs/\n' >> .gitignore
```

## Creating an admin account

```bash
python -m scripts.bootstrap
```


## Application Start

```bash
source .venv/bin/activate

python -m flask --app app run \
  --cert certs/localhost.pem \
  --key certs/localhost-key.pem
```

Open https://localhost:5000


## Accounts and Test Logins
Use the below account information to test the program. 
The admin account needs to be created via the bootstrap script.

| Username | Role | Password |
| --- | --- | --- |
| alex | Warehouse Staff | GroceryDemo-2026! |
| sam | Warehouse Staff | GroceryDemo-2026! |
| jordan | Manager | GroceryDemo-2026! |

# Testing

## Testing with sqlmap and OWASP ZAP
## GitLeaks
## Bandit
## One SQL injection attempt
## One auth test for a failed login with generic error
## One privilege escalation attempt
## Verification the database account is restricted (action outside privileges)



# AI Reflection