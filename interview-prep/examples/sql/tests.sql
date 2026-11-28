INSERT INTO customer (vat_id, name, country_code) VALUES ('DE123456789', 'Auto B GmbH', 'DE');
INSERT INTO product (sku, name, unit_price) VALUES ('BS-100', 'Bremsscheibe vorne', 38.50);
INSERT INTO purchase_order (customer_id) VALUES (1);
INSERT INTO order_line VALUES (1, 1, 1, 200);
SELECT c.name, o.order_id, o.status, p.sku, l.quantity, l.quantity*p.unit_price AS total
FROM customer c JOIN purchase_order o USING (customer_id)
JOIN order_line l USING (order_id) JOIN product p USING (product_id);
\echo '--- NOT NULL'
INSERT INTO customer (vat_id, country_code) VALUES ('DE999', 'DE');
\echo '--- UNIQUE'
INSERT INTO customer (vat_id, name, country_code) VALUES ('DE123456789', 'Copy', 'DE');
\echo '--- CHECK'
INSERT INTO customer (vat_id, name, country_code) VALUES ('X1', 'Bad', 'germany');
\echo '--- FOREIGN KEY'
INSERT INTO purchase_order (customer_id) VALUES (999);
\echo '--- CHECK quantity'
INSERT INTO order_line VALUES (1, 2, 1, 0);
\echo '--- RESTRICT delete'
DELETE FROM customer WHERE customer_id = 1;
\echo '--- IDENTITY manual'
INSERT INTO customer (customer_id, vat_id, name, country_code) VALUES (5, 'DE5', 'X', 'DE');
\echo '--- metadata'
SELECT obj_description('customer'::regclass) AS table_comment;
