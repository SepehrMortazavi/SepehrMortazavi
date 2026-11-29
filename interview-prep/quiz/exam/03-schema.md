# Data Models in Practice

Types, keys, relations, constraints, metadata (PostgreSQL + Pydantic).

20 questions. Choose an answer, then open "Show answer".

---

### 1. Which of these is NOT strictly part of a data model, but of the interface (API) specification that exposes it?

- **A.** Data types such as NUMERIC(12,2)
- **B.** Relations and foreign keys
- **C.** Endpoints such as GET /parts/{id}
- **D.** Constraints such as NOT NULL

<details>
<summary>Show answer</summary>

**C.** Endpoints such as GET /parts/{id}

A data model describes structure: types, relations, constraints, metadata. Endpoints describe how it is accessed and are usually documented together with it in OpenAPI.

<sub>Section: Data Models in Practice · id s1 · Booklet section: 1.5, 2.9</sub>

</details>

### 2. Why use NUMERIC(12,2) instead of FLOAT for money?

- **A.** FLOAT columns cannot be used in SUM or AVG, so totals could not be calculated at all
- **B.** NUMERIC stores exact decimals; FLOAT is binary floating point and introduces rounding errors
- **C.** NUMERIC values are stored encrypted, which is required by accounting rules for money
- **D.** FLOAT cannot store values larger than 32,767, while NUMERIC has no upper limit for amounts

<details>
<summary>Show answer</summary>

**B.** NUMERIC stores exact decimals; FLOAT is binary floating point and introduces rounding errors

0.1 cannot be represented exactly in binary floating point. Money must be exact.

<sub>Section: Data Models in Practice · id s2 · Booklet section: 1.5.1</sub>

</details>

### 3. Why prefer TIMESTAMPTZ for data exchanged between organizations?

- **A.** It needs fewer bytes than DATE and therefore reduces the size of messages between partners
- **B.** It is the only temporal type that can be serialized to JSON without losing information
- **C.** It stores the date only, so partners in different time zones cannot disagree about hours
- **D.** It represents an absolute point in time with time-zone handling, avoiding CET vs. UTC confusion

<details>
<summary>Show answer</summary>

**D.** It represents an absolute point in time with time-zone handling, avoiding CET vs. UTC confusion

Different partners run in different time zones; ambiguous local times cause wrong interpretations.

<sub>Section: Data Models in Practice · id s3 · Booklet section: 1.5.1</sub>

</details>

### 4. What is the PostgreSQL equivalent of a BLOB (binary large object)?

- **A.** BYTEA
- **B.** BLOB
- **C.** VARBINARY(MAX)
- **D.** BINARYTEXT

<details>
<summary>Show answer</summary>

**A.** BYTEA

BLOB is the name in MySQL/Oracle; PostgreSQL uses BYTEA (or large objects).

<sub>Section: Data Models in Practice · id s4 · Booklet section: 1.5.1</sub>

</details>

### 5. When is a JSONB column appropriate?

- **A.** For semi-structured attributes that vary between rows but should still be queryable
- **B.** For every attribute, so that no schema has to be designed and changed later on
- **C.** For amounts of money, because JSONB stores decimal numbers without rounding errors
- **D.** For primary and foreign keys, because JSONB values are compared faster than integers

<details>
<summary>Show answer</summary>

**A.** For semi-structured attributes that vary between rows but should still be queryable

Use it selectively; core attributes still belong in typed columns with constraints.

<sub>Section: Data Models in Practice · id s5 · Booklet section: 1.5.1</sub>

</details>

### 6. What does a PRIMARY KEY guarantee?

- **A.** The column references an existing row in another table of the database
- **B.** Each row is uniquely identifiable: the key is implicitly NOT NULL and UNIQUE
- **C.** Values are generated automatically in ascending order without any gaps
- **D.** Rows are physically stored on disk in the order of this column's values

<details>
<summary>Show answer</summary>

**B.** Each row is uniquely identifiable: the key is implicitly NOT NULL and UNIQUE

Auto-increment is a separate feature (IDENTITY/SERIAL); referencing is a foreign key.

<sub>Section: Data Models in Practice · id s6 · Booklet section: 1.5.2, 1.5.3</sub>

</details>

### 7. What is a FOREIGN KEY?

- **A.** A secret value stored in the database that is used to encrypt columns with personal data
- **B.** A column that references the primary key of another table and enforces referential integrity
- **C.** A column whose values are generated automatically and are unique within its own table
- **D.** An index that speeds up queries which sort or filter rows by the values of one column

<details>
<summary>Show answer</summary>

**B.** A column that references the primary key of another table and enforces referential integrity

Example: purchase_order.customer_id REFERENCES customer(customer_id).

<sub>Section: Data Models in Practice · id s7 · Booklet section: 1.5.2, 1.5.3</sub>

</details>

### 8. What is SERIAL in PostgreSQL?

- **A.** A constraint that guarantees unique, gap-free numbers even when rows are inserted manually by several users at once
- **B.** A notational shortcut (integer column + sequence + default nextval) that does NOT by itself prevent duplicates
- **C.** A foreign-key type that automatically references the primary key of the parent table
- **D.** A text type for product serial numbers that validates their format with a check digit

<details>
<summary>Show answer</summary>

**B.** A notational shortcut (integer column + sequence + default nextval) that does NOT by itself prevent duplicates

The docs: not a true type; add PRIMARY KEY or UNIQUE to prevent duplicates. We inserted id=1 twice into a SERIAL column without error.

<sub>Section: Data Models in Practice · id s8 · Booklet section: 1.5.3</sub>

</details>

### 9. Which of these is a constraint?

- **A.** NUMERIC(12,2)
- **B.** TIMESTAMPTZ
- **C.** VARCHAR(200)
- **D.** CHECK (age &gt;= 18)

<details>
<summary>Show answer</summary>

**D.** CHECK (age &gt;= 18)

NUMERIC(12,2), TIMESTAMPTZ and VARCHAR(200) are data types. Constraints: NOT NULL, UNIQUE, CHECK, PRIMARY KEY, FOREIGN KEY (and DEFAULT in PostgreSQL's grammar).

<sub>Section: Data Models in Practice · id s9 · Booklet section: 1.5.3, 1.5.1</sub>

</details>

### 10. Surrogate key vs. natural (business) key?

- **A.** Surrogate: system-generated without business meaning (customer_id); natural: real-world identifier (VAT ID)
- **B.** Surrogate: key that references another table; natural: key that is defined inside its own table
- **C.** Surrogate: key made of several columns; natural: key that consists of exactly one column
- **D.** Surrogate: real-world identifier such as a VAT ID; natural: number generated by the database system automatically

<details>
<summary>Show answer</summary>

**A.** Surrogate: system-generated without business meaning (customer_id); natural: real-world identifier (VAT ID)

Common design: surrogate primary key + UNIQUE constraint on the business key.

<sub>Section: Data Models in Practice · id s10 · Booklet section: 1.5.2</sub>

</details>

### 11. How is a many-to-many relationship implemented in a relational model?

- **A.** With a foreign key in each of the two tables that points to the primary key of the other table directly
- **B.** With a JSONB array column in one table that lists the primary keys of the other table
- **C.** With a CHECK constraint that compares the values of both tables whenever a row changes
- **D.** With a junction table holding two foreign keys (e.g. order_line between purchase_order and product)

<details>
<summary>Show answer</summary>

**D.** With a junction table holding two foreign keys (e.g. order_line between purchase_order and product)

order_line(order_id → purchase_order, product_id → product).

<sub>Section: Data Models in Practice · id s11 · Booklet section: 1.5.2</sub>

</details>

### 12. ON DELETE RESTRICT vs. ON DELETE CASCADE?

- **A.** RESTRICT applies to UPDATE statements only; CASCADE applies to DELETE statements only
- **B.** RESTRICT sets the children's foreign key to NULL; CASCADE sets it to the default value
- **C.** RESTRICT deletes the children first; CASCADE refuses the delete while children exist
- **D.** RESTRICT blocks deleting a parent that still has children; CASCADE deletes the children too

<details>
<summary>Show answer</summary>

**D.** RESTRICT blocks deleting a parent that still has children; CASCADE deletes the children too

Deleting a customer with orders failed with RESTRICT; deleting an order cascades to its order lines.

<sub>Section: Data Models in Practice · id s12 · Booklet section: 1.5.2, 1.5.3</sub>

</details>

### 13. Which definition creates a composite primary key?

- **A.** REFERENCES purchase_order(order_id)
- **B.** UNIQUE (order_id)
- **C.** order_id SERIAL
- **D.** PRIMARY KEY (order_id, line_no)

<details>
<summary>Show answer</summary>

**D.** PRIMARY KEY (order_id, line_no)

A composite key uses several columns together as the unique identifier.

<sub>Section: Data Models in Practice · id s13 · Booklet section: 1.5.2</sub>

</details>

### 14. You insert an order with customer_id = 999, but no such customer exists. What happens?

- **A.** The order is stored and customer 999 is created automatically
- **B.** A warning is logged but the row is stored
- **C.** The order is stored with customer_id NULL
- **D.** The insert is rejected with a foreign-key violation

<details>
<summary>Show answer</summary>

**D.** The insert is rejected with a foreign-key violation

Real output: violates foreign key constraint "purchase_order_customer_id_fkey" ... Key (customer_id)=(999) is not present.

<sub>Section: Data Models in Practice · id s14 · Booklet section: 1.5.3, 1.5.2</sub>

</details>

### 15. Why can auto-generated IDs (IDENTITY/SERIAL) have gaps?

- **A.** Failed or rolled-back inserts still consume sequence values, so never assume IDs are consecutive
- **B.** Because the sequence skips numbers on purpose so that identifiers cannot be guessed
- **C.** Because identifiers are generated per connection and connections count in steps of ten to avoid conflicts
- **D.** Because UNIQUE constraints remove every identifier that was used in a deleted row

<details>
<summary>Show answer</summary>

**A.** Failed or rolled-back inserts still consume sequence values, so never assume IDs are consecutive

In our test two failed inserts consumed the values 2 and 3: the next customer got id 4, not 2.

<sub>Section: Data Models in Practice · id s15 · Booklet section: 1.5.3</sub>

</details>

### 16. Which of these is metadata?

- **A.** The result set of a SELECT statement, because it is derived from the stored data
- **B.** The rows of the customer table, because they describe real customers of the company and their orders
- **C.** A column comment, its unit, created_at, source, licence and its mapping to the information model
- **D.** The backup file of the database, because it contains a second copy of all the data

<details>
<summary>Show answer</summary>

**C.** A column comment, its unit, created_at, source, licence and its mapping to the information model

Metadata = data about data. In data spaces, the DCAT catalog is essentially metadata.

<sub>Section: Data Models in Practice · id s16 · Booklet section: 1.3, 1.5</sub>

</details>

### 17. Where should validation happen in a well-designed service?

- **A.** In both places: the API layer (e.g. Pydantic) for early, clear errors and the database constraints as the last line of defence
- **B.** Only in the user interface, because validating again in the API and database is redundant work
- **C.** Only in the API layer, because database constraints slow down inserts and should be avoided
- **D.** Only in the database, because constraints are the single source of truth and APIs should pass data through unchanged to the tables

<details>
<summary>Show answer</summary>

**A.** In both places: the API layer (e.g. Pydantic) for early, clear errors and the database constraints as the last line of defence

Pydantic rejected country 'de', status 'LOST', quantity 0 and 3 decimals before anything reached the database.

<sub>Section: Data Models in Practice · id s17 · Booklet section: 1.6</sub>

</details>

### 18. You insert a manual value into a column defined GENERATED ALWAYS AS IDENTITY. What happens?

- **A.** The value is stored and the sequence continues after it, exactly as with SERIAL
- **B.** The column is converted to GENERATED BY DEFAULT and a warning is written to the log
- **C.** The value is silently replaced by the next sequence value and the insert succeeds
- **D.** Error: cannot insert a non-DEFAULT value (unless OVERRIDING SYSTEM VALUE is used)

<details>
<summary>Show answer</summary>

**D.** Error: cannot insert a non-DEFAULT value (unless OVERRIDING SYSTEM VALUE is used)

GENERATED ALWAYS protects the identity column; BY DEFAULT would allow manual values.

<sub>Section: Data Models in Practice · id s18 · Booklet section: 1.5.3</sub>

</details>

### 19. What does DEFAULT do in a column definition?

- **A.** It makes the column's values unique by generating a new one for each row
- **B.** It restricts the column to one fixed value that can never be changed later
- **C.** It forbids NULL values, so every insert has to provide a value for the column explicitly every time
- **D.** It supplies a value when an insert gives none; it does not restrict which values are allowed

<details>
<summary>Show answer</summary>

**D.** It supplies a value when an insert gives none; it does not restrict which values are allowed

PostgreSQL lists it in the column-constraint grammar, but conceptually it sets a value instead of limiting values.

<sub>Section: Data Models in Practice · id s19 · Booklet section: 1.5.3</sub>

</details>

### 20. Which pair are both constraints that implement relations and identity in a relational data model?

- **A.** SERIAL and IDENTITY
- **B.** PRIMARY KEY and FOREIGN KEY
- **C.** NOT NULL and DEFAULT
- **D.** CHECK and JSONB

<details>
<summary>Show answer</summary>

**B.** PRIMARY KEY and FOREIGN KEY

Relations are expressed with keys; the database enforces them as constraints.

<sub>Section: Data Models in Practice · id s20 · Booklet section: 1.5.3, 1.5.2</sub>

</details>
