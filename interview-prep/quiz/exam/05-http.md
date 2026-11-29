# HTTP, APIs & REST

Requests, methods, idempotency, status codes, API, OpenAPI, REST.

19 questions. Choose an answer, then open "Show answer".

---

### 1. What are the parts of an HTTP request?

- **A.** Source port, destination port, sequence number, flags
- **B.** Status code, reason phrase, headers, body
- **C.** Method, request target (path), headers, body
- **D.** Domain name, IP address, certificate, session key

<details>
<summary>Show answer</summary>

**C.** Method, request target (path), headers, body

Status codes belong to responses. IP/MAC/ports belong to lower layers.

<sub>Section: HTTP, APIs &amp; REST · id h1 · Booklet section: 2.8</sub>

</details>

### 2. Which HTTP methods are idempotent?

- **A.** Only GET and HEAD
- **B.** GET, POST and DELETE
- **C.** GET, PUT and DELETE
- **D.** POST, PUT and PATCH

<details>
<summary>Show answer</summary>

**C.** GET, PUT and DELETE

Repeating PUT 'set quantity to 42' ten times gives the same result. POST creates something new every time.

<sub>Section: HTTP, APIs &amp; REST · id h2 · Booklet section: 2.8</sub>

</details>

### 3. Why does idempotency matter in practice?

- **A.** If a request's outcome is unknown (e.g. network failure), an idempotent request can be safely retried
- **B.** Idempotent requests are encrypted twice, so they may be sent over networks that are not trusted by the organization
- **C.** Idempotent requests need no authentication, because repeating them cannot change any data
- **D.** Idempotent requests are cached by every proxy, so they are always answered faster than others

<details>
<summary>Show answer</summary>

**A.** If a request's outcome is unknown (e.g. network failure), an idempotent request can be safely retried

Retrying a POST may create a duplicate order; retrying a PUT/DELETE does not change the end state.

<sub>Section: HTTP, APIs &amp; REST · id h3 · Booklet section: 2.8</sub>

</details>

### 4. 401 vs. 403?

- **A.** 401: the server doesn't know who you are (authentication failed); 403: it knows you but you lack permission (authorization)
- **B.** 401: you are logged in but lack permission (authorization); 403: the server doesn't know who you are (authentication)
- **C.** 401: the request body is not valid JSON; 403: the JSON is valid but violates the schema of the API
- **D.** 401: the requested resource does not exist; 403: the resource exists but was moved to another address

<details>
<summary>Show answer</summary>

**A.** 401: the server doesn't know who you are (authentication failed); 403: it knows you but you lack permission (authorization)

Our API: no key → 401, wrong key → 403. RFC 9110 also allows 401 for a key that was sent but not accepted; an API should document which one it uses.

<sub>Section: HTTP, APIs &amp; REST · id h4 · Booklet section: 2.8, 2.11</sub>

</details>

### 5. You POST a part whose ID already exists. Which status code fits best?

- **A.** 201 Created
- **B.** 500 Internal Server Error
- **C.** 404 Not Found
- **D.** 409 Conflict

<details>
<summary>Show answer</summary>

**D.** 409 Conflict

Our API returned 409 for the duplicate P-200.

<sub>Section: HTTP, APIs &amp; REST · id h5 · Booklet section: 2.8</sub>

</details>

### 6. FastAPI returns 422 when quantity = "many". Why?

- **A.** The API key in the header is missing, so FastAPI rejects the request before validating it
- **B.** The request body is not syntactically valid JSON, so the server could not parse it at all and returned an error instead
- **C.** The request is syntactically fine JSON, but its content fails schema validation (quantity must be an integer)
- **D.** The database rejected the insert because of a CHECK constraint on the quantity column

<details>
<summary>Show answer</summary>

**C.** The request is syntactically fine JSON, but its content fails schema validation (quantity must be an integer)

422 Unprocessable Content: the Pydantic model rejected the value.

<sub>Section: HTTP, APIs &amp; REST · id h6 · Booklet section: 2.8, 1.6</sub>

</details>

### 7. What does a status code in the 5xx range mean?

- **A.** An error on the server side
- **B.** A successful request without a body
- **C.** An error caused by the client's request
- **D.** A redirect to another address

<details>
<summary>Show answer</summary>

**A.** An error on the server side

2xx success, 3xx redirection, 4xx client error, 5xx server error.

<sub>Section: HTTP, APIs &amp; REST · id h7 · Booklet section: 2.8</sub>

</details>

### 8. What is an API?

- **A.** A graphical user interface through which people operate a program with mouse and keyboard on a screen
- **B.** A network protocol that defines how packets are routed between two software systems
- **C.** A database interface that lets applications run SQL statements over a network connection
- **D.** A contract between software components: what can be requested, in which form, and what comes back

<details>
<summary>Show answer</summary>

**D.** A contract between software components: what can be requested, in which form, and what comes back

A Web API is an API over HTTP. The implementation behind it stays hidden.

<sub>Section: HTTP, APIs &amp; REST · id h8 · Booklet section: 2.9</sub>

</details>

### 9. What is OpenAPI?

- **A.** A security standard that defines how API keys and tokens are issued and validated
- **B.** A standard, machine-readable format to describe HTTP APIs (paths, methods, schemas); FastAPI generates it at /openapi.json
- **C.** A public catalogue of free web APIs that anyone can call without registration or API key in advance, sorted by topic
- **D.** An open-source web framework for Python that is used as a faster alternative to FastAPI

<details>
<summary>Show answer</summary>

**B.** A standard, machine-readable format to describe HTTP APIs (paths, methods, schemas); FastAPI generates it at /openapi.json

The page /docs shows the same description as interactive documentation. EDC's Management API is also documented with OpenAPI.

<sub>Section: HTTP, APIs &amp; REST · id h9 · Booklet section: 2.9</sub>

</details>

### 10. What is REST?

- **A.** A data format based on JSON that web services use to describe resources and their links
- **B.** A protocol standardized by the IETF in RFC 9110 as the successor of HTTP for web services on the internet
- **C.** A Python library for building web services that was the predecessor of FastAPI and Flask
- **D.** An architectural style defined by Roy Fielding (2000), not a protocol; it typically runs on HTTP

<details>
<summary>Show answer</summary>

**D.** An architectural style defined by Roy Fielding (2000), not a protocol; it typically runs on HTTP

Principles: client–server, stateless, cacheable, uniform interface, layered system, optional code on demand.

<sub>Section: HTTP, APIs &amp; REST · id h10 · Booklet section: 2.10</sub>

</details>

### 11. REST API vs. RESTful API?

- **A.** A RESTful API is a REST API that additionally keeps a session for each client on the server side
- **B.** Often used interchangeably; strictly, 'RESTful' means all REST constraints are met, which most real APIs only partly do (e.g. no HATEOAS)
- **C.** A REST API is read-only (GET), while a RESTful API also supports writing with POST, PUT and DELETE
- **D.** A REST API returns XML and a RESTful API returns JSON; apart from the format they follow the same rules and use the same HTTP methods and status codes

<details>
<summary>Show answer</summary>

**B.** Often used interchangeably; strictly, 'RESTful' means all REST constraints are met, which most real APIs only partly do (e.g. no HATEOAS)

Saying this honestly in an interview shows you understand the origin of the term.

<sub>Section: HTTP, APIs &amp; REST · id h11 · Booklet section: 2.10</sub>

</details>

### 12. Which design follows REST principles?

- **A.** DELETE /parts/BS-100
- **B.** GET /deleteAllParts
- **C.** POST /deletePart?id=BS-100
- **D.** POST /parts/BS-100/getQuantity

<details>
<summary>Show answer</summary>

**A.** DELETE /parts/BS-100

The URL names the resource (noun); the HTTP method is the verb.

<sub>Section: HTTP, APIs &amp; REST · id h12 · Booklet section: 2.10</sub>

</details>

### 13. What does 'stateless' mean in REST?

- **A.** Requests carry no credentials; the server recognizes each client by the session that was opened at login
- **B.** The server stores no data permanently; every response is computed from scratch and nothing is written to a database or kept in memory between two requests
- **C.** Each request carries all information needed (e.g. credentials); the server keeps no session state between requests, which eases horizontal scaling
- **D.** The client may not store responses; every piece of information must be requested again each time it is needed

<details>
<summary>Show answer</summary>

**C.** Each request carries all information needed (e.g. credentials); the server keeps no session state between requests, which eases horizontal scaling

That is why the API key is sent with every request.

<sub>Section: HTTP, APIs &amp; REST · id h13 · Booklet section: 2.10</sub>

</details>

### 14. Authentication vs. authorization?

- **A.** Authentication: who are you? Authorization: are you allowed to do this?
- **B.** Authentication: are you allowed? Authorization: who are you?
- **C.** Both mean encryption
- **D.** Both are the same

<details>
<summary>Show answer</summary>

**A.** Authentication: who are you? Authorization: are you allowed to do this?

Data spaces build heavily on both: organizational identity (DCP) and usage rights (policies).

<sub>Section: HTTP, APIs &amp; REST · id h14 · Booklet section: 2.11</sub>

</details>

### 15. What does the request header 'Accept: application/json' express?

- **A.** That the client accepts the terms of use
- **B.** That the request body is JSON
- **C.** The response format the client prefers
- **D.** That the server must use TLS

<details>
<summary>Show answer</summary>

**C.** The response format the client prefers

Content-Type describes the body you send; Accept describes what you want back.

<sub>Section: HTTP, APIs &amp; REST · id h15 · Booklet section: 2.8</sub>

</details>

### 16. Which document standardizes HTTP semantics (methods, status codes)?

- **A.** RFC 9110
- **B.** ISO 3166
- **C.** RFC 3444
- **D.** RFC 8259

<details>
<summary>Show answer</summary>

**A.** RFC 9110

RFC 8259 = JSON, ISO 3166 = country codes, RFC 3444 = information vs. data models.

<sub>Section: HTTP, APIs &amp; REST · id h16 · Booklet section: 2.8, Appendix E</sub>

</details>

### 17. PUT vs. PATCH?

- **A.** PUT changes one field; PATCH replaces everything
- **B.** PUT creates a resource; PATCH deletes one
- **C.** PUT replaces the whole resource; PATCH changes part of it
- **D.** PUT is for JSON bodies; PATCH is for XML bodies

<details>
<summary>Show answer</summary>

**C.** PUT replaces the whole resource; PATCH changes part of it

PUT is idempotent by definition; PATCH is not guaranteed to be.

<sub>Section: HTTP, APIs &amp; REST · id h17 · Booklet section: 2.8</sub>

</details>

### 18. Which HTTP method is 'safe' (does not change server state)?

- **A.** PUT
- **B.** DELETE
- **C.** GET
- **D.** POST

<details>
<summary>Show answer</summary>

**C.** GET

Safe methods are read-only. PUT and DELETE are idempotent but not safe.

<sub>Section: HTTP, APIs &amp; REST · id h18 · Booklet section: 2.8</sub>

</details>

### 19. Which status code should a successful POST that created a resource return?

- **A.** 302 Found
- **B.** 201 Created
- **C.** 204 No Content
- **D.** 200 OK with an empty body

<details>
<summary>Show answer</summary>

**B.** 201 Created

Our API and the DSP endpoints (/negotiations/request, /transfers/request) answered 201.

<sub>Section: HTTP, APIs &amp; REST · id h19 · Booklet section: 2.8, 3.5.4</sub>

</details>
