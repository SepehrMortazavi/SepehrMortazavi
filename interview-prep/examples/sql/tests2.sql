\echo '--- CHECK regex'
INSERT INTO customer (vat_id, name, country_code) VALUES ('X1', 'Bad', 'de');
\echo '--- SERIAL without PRIMARY KEY/UNIQUE'
CREATE TEMP TABLE demo_serial (id SERIAL, label TEXT);
INSERT INTO demo_serial (label) VALUES ('a'), ('b');
INSERT INTO demo_serial (id, label) VALUES (1, 'manual duplicate');
SELECT * FROM demo_serial ORDER BY id;
