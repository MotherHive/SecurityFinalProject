CREATE ROLE warehouse_staff;
CREATE ROLE admin LOGIN;
CREATE ROLE manager;
CREATE ROLE auth;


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

-- Authentication
GRANT SELECT (id, username, password, role) ON users
TO auth;