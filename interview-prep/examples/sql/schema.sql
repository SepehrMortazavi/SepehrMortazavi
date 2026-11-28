DROP TABLE IF EXISTS order_line, purchase_order, product, customer;

CREATE TABLE customer (
    customer_id   BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,   -- surrogate key, auto-numbered
    vat_id        VARCHAR(20)  NOT NULL UNIQUE,                      -- business key (USt-IdNr.)
    name          VARCHAR(200) NOT NULL,
    country_code  CHAR(2)      NOT NULL CHECK (country_code ~ '^[A-Z]{2}$'),  -- ISO 3166-1 alpha-2
    is_active     BOOLEAN      NOT NULL DEFAULT TRUE,
    extra         JSONB,                                             -- semi-structured attributes
    created_at    TIMESTAMPTZ  NOT NULL DEFAULT now()
);

CREATE TABLE product (
    product_id    BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    sku           VARCHAR(40)   NOT NULL UNIQUE,
    name          TEXT          NOT NULL,
    unit_price    NUMERIC(12,2) NOT NULL CHECK (unit_price >= 0),   -- exact decimal, never float for money
    datasheet     BYTEA                                             -- binary (PDF)
);

CREATE TABLE purchase_order (
    order_id      BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    customer_id   BIGINT NOT NULL REFERENCES customer(customer_id) ON DELETE RESTRICT,  -- FK
    order_date    DATE   NOT NULL DEFAULT CURRENT_DATE,
    status        VARCHAR(12) NOT NULL DEFAULT 'OPEN'
                  CHECK (status IN ('OPEN','CONFIRMED','SHIPPED','CANCELLED'))
);

CREATE TABLE order_line (
    order_id      BIGINT  NOT NULL REFERENCES purchase_order(order_id) ON DELETE CASCADE,
    line_no       INTEGER NOT NULL,
    product_id    BIGINT  NOT NULL REFERENCES product(product_id),
    quantity      INTEGER NOT NULL CHECK (quantity > 0),
    PRIMARY KEY (order_id, line_no)                                  -- composite key
);

COMMENT ON TABLE  customer IS 'Maps to UBL cac:BuyerCustomerParty';
COMMENT ON COLUMN customer.country_code IS 'ISO 3166-1 alpha-2';
