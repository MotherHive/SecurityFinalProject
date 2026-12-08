CREATE ROLE warehouse_staff NOLOGIN;
CREATE ROLE admin NOLOGIN;
CREATE ROLE manager NOLOGIN;
CREATE ROLE auth NOLOGIN;

-- Create login accounts
CREATE ROLE warehouse_app LOGIN;
GRANT warehouse_staff TO warehouse_app;

CREATE ROLE manager_app LOGIN;
GRANT manager TO manager_app;

CREATE ROLE admin_app LOGIN;
GRANT admin TO admin_app;

CREATE ROLE auth_app LOGIN;
GRANT auth TO auth_app;


-- Allow these roles to access the public schema
GRANT USAGE ON SCHEMA public
TO warehouse_staff, manager, admin, auth;

-- Warehouse Staff
GRANT SELECT ON products, orders, order_items
TO warehouse_staff;

GRANT UPDATE (status) ON orders
TO warehouse_staff;

-- Manager
GRANT SELECT ON products, orders, order_items
TO manager;

GRANT UPDATE (approved) ON orders
TO manager;

-- Admin
GRANT SELECT, INSERT, UPDATE ON users
TO admin;

GRANT USAGE ON SEQUENCE public.users_id_seq
TO admin;

-- Authentication
GRANT SELECT (id, username, password, role, failed_login_attempts) ON users
TO auth;

GRANT UPDATE (failed_login_attempts) ON users
TO auth;
