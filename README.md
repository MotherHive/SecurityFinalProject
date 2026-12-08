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
- [x] Testing with sqlmap and OWASP ZAP
- [x] GitLeaks
- [x] Bandit
- [x] One SQL injection attempt
- [x] One auth test for a failed login with generic error
- [x] One privilege escalation attempt
- [x] Verification the database account is restricted (action outside privileges)

### README
- [x] Start-up instructions
- [x] Required software and versions
- [x] Setup scripts
- [x] Env setting
- [x] Application start
- [x] requirements.txt confirmed
- [x] AI chat logs and reflection 


### BONUS
- [x] CSRF Protection
- [x] Segregation of duties
- [x] Session hardening
- [x] Brute-force protection (Technically this was required though?)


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

## Adding Users

Replace the demo password with any password > 15 characters.
```bash
.venv/bin/python -c "from app import bcrypt; print(bcrypt.generate_password_hash('GroceryDemo-2026!').decode())"
```

Login with admin.
```bash
psql -h 127.0.0.1 -U admin_app -d database -W
```

Add hash and enter any username or role.
```text
INSERT INTO public.users (username, password, role)
VALUES ('newuser', 'PASTE_HASH_HERE', 'warehouse_staff');
```


# Testing

## sqlmap
```text
[14:23:49] [INFO] testing if the target URL content is stable
[14:23:49] [INFO] target URL content is stable
[14:23:49] [WARNING] heuristic (basic) test shows that POST parameter 'username' might not be SQL injectable
[14:23:49] [INFO] testing for SQL injection on POST parameter 'username'
[14:23:49] [INFO] testing 'AND boolean-based blind - WHERE or HAVING clause'
[14:23:49] [WARNING] reflective value(s) found and filtered out
[14:23:50] [INFO] testing 'Boolean-based blind - Parameter replace (original value)'
[14:23:50] [INFO] testing 'Generic inline queries'
[14:23:50] [INFO] testing 'PostgreSQL AND error-based - WHERE or HAVING clause'
[14:23:50] [INFO] testing 'PostgreSQL > 8.1 stacked queries (comment)'
[14:23:50] [WARNING] time-based comparison requires larger statistical model, please wait.......... (done)                    
[14:23:50] [INFO] testing 'PostgreSQL > 8.1 AND time-based blind'
it is recommended to perform only basic UNION tests if there is not at least one other (potential) technique found. Do you want to reduce the number of requests? [Y/n] Y
[14:23:50] [INFO] testing 'Generic UNION query (NULL) - 1 to 10 columns'
[14:23:51] [WARNING] POST parameter 'username' does not seem to be injectable
[14:23:51] [CRITICAL] all tested parameters do not appear to be injectable. Try to increase values for '--level'/'--risk' options if you wish to perform more tests. If you suspect that there is some kind of protection mechanism involved (e.g. WAF) maybe you could try to use option '--tamper' (e.g. '--tamper=space2comment') and/or switch '--random-agent'
```

## OWASP zap
There was more info but I attached the descriptions.

1st Run (2 medium; 3 low warnings):
```text
Content Security Policy (CSP) is an added layer of security that helps to detect and mitigate certain types of attacks, including Cross Site Scripting (XSS) and data injection attacks. These attacks are used for everything from data theft to site defacement or distribution of malware. CSP provides a set of standard HTTP headers that allow website owners to declare approved sources of content that browsers should be allowed to load on that page — covered types are JavaScript, CSS, HTML frames, fonts, images and embeddable objects such as Java applets, ActiveX, audio and video files.


Modern Web browsers support the Content-Security-Policy and X-Frame-Options HTTP headers. Ensure one of them is set on all web pages returned by your site/app.
If you expect the page to be framed only by pages on your server (e.g. it's part of a FRAMESET) then you'll want to use SAMEORIGIN, otherwise if you never expect the page to be framed, you should use DENY. Alternatively consider implementing Content Security Policy's "frame-ancestors" directive.

The web/application server is leaking version information via the "Server" HTTP response header. Access to such information may facilitate attackers identifying other vulnerabilities your web/application server is subject to.

HTTP Strict Transport Security (HSTS) is a web security policy mechanism whereby a web server declares that complying user agents (such as a web browser) are to interact with it using only secure HTTPS connections (i.e. HTTP layered over TLS/SSL). HSTS is an IETF standards track protocol and is specified in RFC 6797.

The Anti-MIME-Sniffing header X-Content-Type-Options was not set to 'nosniff'. This allows older versions of Internet Explorer and Chrome to perform MIME-sniffing on the response body, potentially causing the response body to be interpreted and displayed as a content type other than the declared content type. Current (early 2014) and legacy versions of Firefox will use the declared content type (if one is set), rather than performing MIME-sniffing.
```

2nd Run passed with no warnings after fixes.

## GitLeaks
```text

    ○
    │╲
    │ ○
    ○ ░
    ░    gitleaks

2:24PM INF 35 commits scanned.
2:24PM INF scanned ~45054 bytes (45.05 KB) in 83.3ms
2:24PM INF no leaks found
```

No leaks found.

## Bandit
```text
app.py:182: B201 [HIGH] A Flask app appears to be run with debug=True, which exposes the Werkzeug debugger and allows the execution of arbitrary code.
```

1 warning about debug=True.
That will stay that way for testing purposes but should be turned off in prod.


## One SQL injection attempt
Enter username:
```text
' OR '1'='1' --
```
Alongside any valid password.

Results:
```text
Login

Invalid username or password.
```

Logs:
```text
{"timestamp": "2026-12-08T19:50:30.634770+00:00", "event_type": "login", "username": "' OR '1'='1' --", "source_ip": "127.0.0.1", "outcome": "failure"}
```


## One auth test for a failed login with generic error
Bad username or bad password both supply:
```text
Login

Invalid username or password.
```

## One privilege escalation attempt
1. Log in with Alex.
2. Go to /orders
3. Use F12 + Console to execute:
```javascript
(async () => {
  const page = await (await fetch('/login')).text();
  const token = new DOMParser()
    .parseFromString(page, 'text/html')
    .querySelector('[name="csrf_token"]').value;

  const response = await fetch('/orders', {
    method: 'POST',
    body: new URLSearchParams({
      order_id: '2005',
      approve: '1',
      csrf_token: token
    })
  });

  console.log('Approval attempt: HTTP', response.status);
})();
```

Result:
```text
Approval attempt: HTTP 403
```

## Verification the database account is restricted (action outside privileges)
Attempt to have a warehouse worker approve an order.
```bash
psql -h 127.0.0.1 -U warehouse_app -d database -W \
  -c "SELECT current_user;" \
  -c "BEGIN; UPDATE public.orders SET approved = TRUE WHERE id = 2005; ROLLBACK;"
```

Result:
```text
 current_user  
---------------
 warehouse_app
(1 row)

BEGIN
ERROR:  permission denied for table orders
```


# AI Reflection 
* Chat Logs: https://chatgpt.com/share/6b186552-8914-83e9-9f6f-8557dec1577d

I'd say I used AI differently in the project. I wanted to take the time to learn the tools I was using. 
Overall, compard to other project I work on, this project gave the privilege of taking my time with the tools. 
Although, security is something you either know or you don't, so judging the acceptability of my project can be difficult.
All AI chat was without access to the code (in the browser), which was a good barrier to draw I think.
Sometimes when I googled questions, Gemini also piped in. It's sort of hard to seperate it from workflow these days with all the integrations.