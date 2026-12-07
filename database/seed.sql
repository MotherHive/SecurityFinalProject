-- Fictional demonstration data for the grocery order management project.
-- Run once against a newly initialized development/demo database.
-- The first Admin account is created separately through the Flask CLI bootstrap.
-- Run as a trusted setup account, NOT a restricted Flask runtime account.
--
-- Demo account usernames: alex, sam (warehouse_staff), jordan (manager).
-- Passwords are stored below as bcrypt hashes, not plaintext.
-- Document the fictional demo password in your README as permitted by the assignment.

BEGIN;

-- Refuse to overwrite or duplicate existing business data.
DO $$
BEGIN
    IF EXISTS (SELECT 1 FROM public.products)
       OR EXISTS (SELECT 1 FROM public.orders)
       OR EXISTS (SELECT 1 FROM public.order_items) THEN
        RAISE EXCEPTION 'Seed expects empty products, orders, and order_items tables';
    END IF;
END
$$;

-- Fictional staff members. No Admin is inserted here: use your bootstrap CLI.
INSERT INTO public.users (username, password, role) VALUES
    ('alex', '$2b$12$iUAq/LfmdJinWCi285UmF.eV.yGGBBVJhbWRzb0hgKW1tQV9rhw5y', 'warehouse_staff'),
    ('sam', '$2b$12$prpqYCgz8XgHXYEIs1N6f.Gb5iiqV4o8opFmxnKEZ8ntY4Lz4bcsi', 'warehouse_staff'),
    ('jordan', '$2b$12$Zc7L7J7mshdardxNNtH0S.rOl97otMgVeLHyZ72qHbtlDviSqzKW.', 'manager');

-- Stable product IDs make the order-items examples easy to follow.
INSERT INTO public.products (id, name, price) VALUES
    (1001, 'Apples (3 lb bag)', 4.49),
    (1002, 'Bananas (bunch)', 1.89),
    (1003, 'Whole Milk (1 gal)', 4.19),
    (1004, 'Eggs (12 ct)', 3.99),
    (1005, 'Wheat Bread (loaf)', 2.79),
    (1006, 'White Rice (5 lb)', 6.49),
    (1007, 'Carrots (2 lb bag)', 2.29),
    (1008, 'Chicken Breast (2 lb)', 10.99),
    (1009, 'Potatoes (5 lb)', 4.99),
    (1010, 'Orange Juice (52 oz)', 3.79);

-- Your created_at default is Python-side, so raw SQL supplies it explicitly.
-- The last two orders demonstrate finished-but-unapproved and approved orders.
INSERT INTO public.orders (id, status, approved, created_at) VALUES
    (2001, 'pending',    FALSE, NOW() - INTERVAL '6 hours'),
    (2002, 'processing', FALSE, NOW() - INTERVAL '1 day'),
    (2003, 'shipped',    FALSE, NOW() - INTERVAL '2 days'),
    (2004, 'delivered',  FALSE, NOW() - INTERVAL '3 days'),
    (2005, 'finished',   FALSE, NOW() - INTERVAL '4 days'),
    (2006, 'finished',   TRUE,  NOW() - INTERVAL '5 days');

-- Each order item links an order to a product and has a positive quantity.
INSERT INTO public.order_items (id, order_id, product_id, quantity) VALUES
    (3001, 2001, 1001, 12),
    (3002, 2001, 1003, 8),
    (3003, 2002, 1004, 18),
    (3004, 2002, 1005, 16),
    (3005, 2003, 1006, 10),
    (3006, 2003, 1007, 24),
    (3007, 2004, 1008, 6),
    (3008, 2004, 1009, 15),
    (3009, 2005, 1002, 20),
    (3010, 2005, 1010, 12),
    (3011, 2006, 1001, 10),
    (3012, 2006, 1004, 12),
    (3013, 2006, 1005, 10);

-- Explicit IDs do not automatically advance SERIAL sequences.
-- Advance them so later SQLAlchemy INSERTs don't reuse seed IDs.
SELECT setval(pg_get_serial_sequence('public.products', 'id'),
              (SELECT MAX(id) FROM public.products), TRUE);
SELECT setval(pg_get_serial_sequence('public.orders', 'id'),
              (SELECT MAX(id) FROM public.orders), TRUE);
SELECT setval(pg_get_serial_sequence('public.order_items', 'id'),
              (SELECT MAX(id) FROM public.order_items), TRUE);

COMMIT;
