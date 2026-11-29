# Comprehensive Exam

All sections mixed.

215 questions. Choose an answer, then open "Show answer".

---

### 1. Which is a sensible set of things to evaluate in a RAG system?

- **A.** How fluent and confident the answers sound to test readers, measured with a survey after each release
- **B.** The training loss of the language model on the indexed documents, measured after each indexing run
- **C.** The number of documents in the index, the dimension of the embedding vectors and the size of the model in parameters that is used to generate the answers
- **D.** Retrieval quality (are the right chunks found), groundedness and citation correctness of answers, answer correctness, leakage, latency and cost

<details>
<summary>Show answer</summary>

**D.** Retrieval quality (are the right chunks found), groundedness and citation correctness of answers, answer correctness, leakage, latency and cost

Research roles expect you to say how you would measure that something is better.

<sub>Section: LLMs, Agents, MCP &amp; RAG · id a22 · Booklet section: 4.6</sub>

</details>

### 2. What is the Secure Token Service (STS) in DCP?

- **A.** A central login service run by the dataspace authority
- **B.** An issuer's service that signs membership credentials
- **C.** A participant's own service that creates its self-issued ID tokens
- **D.** The provider's data plane component that signs EDR tokens

<details>
<summary>Show answer</summary>

**C.** A participant's own service that creates its self-issued ID tokens

Each participant runs (logically) a participant agent, an STS and a Credential Service.

<sub>Section: Data Spaces, DSP &amp; EDC · id ds28 · Booklet section: 3.6.3</sub>

</details>

### 3. What is OpenAPI?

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

### 4. Which elements make up an ODRL rule as used in DSP offers?

- **A.** A subject (user), a role and a list of HTTP methods the role may call on the provider's endpoints
- **B.** A rule type (permission, prohibition or duty) with an action and optional constraints (leftOperand, operator, rightOperand)
- **C.** A source address, a destination address and a port range for which the connection is allowed or denied
- **D.** A table name, a column name and a comparison value, combined into a WHERE clause that filters the dataset before it is transferred

<details>
<summary>Show answer</summary>

**B.** A rule type (permission, prohibition or duty) with an action and optional constraints (leftOperand, operator, rightOperand)

Example: permission / action 'use' / constraint Region eq EU. Policy types in DSP: Offer and Agreement.

<sub>Section: Data Spaces, DSP &amp; EDC · id ds21 · Booklet section: 3.7</sub>

</details>

### 5. You POST a 'ContractRequest' to the consumer's Management API. What happens on the wire between the connectors?

- **A.** The consumer's data plane opens a connection to the provider's data plane, and the two data planes negotiate the contract
- **B.** The consumer connector sends a DSP ContractRequestMessage to the provider's protocol endpoint and both connectors run the negotiation state machine
- **C.** The consumer's Management API forwards the same JSON unchanged to the provider's Management API, which stores the agreement directly for both companies
- **D.** Nothing is sent yet; the agreement is created locally and exchanged only when the first transfer for it is started

<details>
<summary>Show answer</summary>

**B.** The consumer connector sends a DSP ContractRequestMessage to the provider's protocol endpoint and both connectors run the negotiation state machine

Management API objects are EDC-internal commands; DSP messages are the interoperable protocol. The provider's log showed 'DSP: Incoming ContractRequestMessage'.

<sub>Section: EDC in Practice · id e4 · Booklet section: 3.8.2, 3.8.5</sub>

</details>

### 6. Container vs. virtual machine?

- **A.** A container can run only one programming language; a virtual machine can run several languages at the same time, in parallel
- **B.** A container isolates processes but shares the host's kernel; a virtual machine runs a complete separate operating system
- **C.** A container needs a hypervisor in order to start; a virtual machine is started from an image directly by the Docker daemon
- **D.** A container runs a complete operating system; a virtual machine shares the host's kernel with all other machines

<details>
<summary>Show answer</summary>

**B.** A container isolates processes but shares the host's kernel; a virtual machine runs a complete separate operating system

Hence containers are smaller and start faster.

<sub>Section: Engineering, Research &amp; the Case · id g7 · Booklet section: 6.3</sub>

</details>

### 7. What is the basic difference between federated learning and F-RAG?

- **A.** Federated learning needs a data space as its technical basis; F-RAG works only inside the internal network of a single organization
- **B.** Federated learning exchanges documents between the participants; F-RAG exchanges model weights between them after every single question
- **C.** Federated learning is used for text data; F-RAG is used for images and sensor data coming from machines
- **D.** Federated learning collaborates at training time and changes the model; F-RAG gives access to distributed data at inference time

<details>
<summary>Show answer</summary>

**D.** Federated learning collaborates at training time and changes the model; F-RAG gives access to distributed data at inference time

Pattern 1 versus pattern 2 of AI Spaces.

<sub>Section: Federated AI &amp; AI Spaces · id f10 · Booklet section: 5.1</sub>

</details>

### 8. Why does a ContractRequestMessage carry a callbackAddress?

- **A.** It is the address of the provider's data plane from which the data will be pulled after the agreement
- **B.** It is the address to which the provider sends the invoice once the negotiation is finalized
- **C.** DSP is asynchronous: the provider answers later by sending messages to the consumer's callback endpoints
- **D.** It is the address of the credential issuer that the provider contacts to verify the consumer

<details>
<summary>Show answer</summary>

**C.** DSP is asynchronous: the provider answers later by sending messages to the consumer's callback endpoints

The initial POST returns 201 with state REQUESTED; agreement, events and termination arrive later at /:callback/negotiations/:consumerPid/…

<sub>Section: Data Spaces, DSP &amp; EDC · id ds9 · Booklet section: 3.5.4</sub>

</details>

### 9. What is a DID (decentralized identifier)?

- **A.** A domain name protected by a TLS certificate; the certificate itself contains the participant's credentials
- **B.** A number assigned by the dataspace authority that is looked up in a central participant directory to find a company
- **C.** An identifier such as did:web:company.example that resolves to a DID document containing public keys and service endpoints
- **D.** A random identifier created for each negotiation so that provider and consumer can refer to the same process

<details>
<summary>Show answer</summary>

**C.** An identifier such as did:web:company.example that resolves to a DID document containing public keys and service endpoints

In DCP the iss and sub claims of the self-issued ID token are the participant's DID. The DID document also lists the participant's Credential Service endpoint.

<sub>Section: Data Spaces, DSP &amp; EDC · id ds20 · Booklet section: 3.6.1</sub>

</details>

### 10. Which four use cases does the 'AI Spaces' paper present?

- **A.** Energy trading between households, digital product passports for batteries, port logistics, and public administration
- **B.** Customer service chatbots, automatic translation of contracts, code generation for ERP systems, and marketing analytics
- **C.** Automated delivery adjustment in (pharmaceutical) supply chains, new product development, healthcare, and next-generation smart buildings
- **D.** Autonomous driving in mixed traffic, predictive maintenance of wind turbines, fraud detection in banking, and precision farming for small farms

<details>
<summary>Show answer</summary>

**C.** Automated delivery adjustment in (pharmaceutical) supply chains, new product development, healthcare, and next-generation smart buildings

Sections 1.1 to 1.4 of the paper.

<sub>Section: The Role &amp; Research · id c12 · Booklet section: 5.1</sub>

</details>

### 11. Horizontal vs. vertical federated learning?

- **A.** Horizontal: the clients are mobile phones of end users. Vertical: the clients are data centres arranged in a hierarchy of regional servers
- **B.** Horizontal: model weights are averaged by the coordinator. Vertical: the raw data is copied to the coordinator before the training starts
- **C.** Horizontal: used for language models only. Vertical: used for image models such as cell segmentation networks
- **D.** Horizontal: same features, different samples (several hospitals). Vertical: same samples, different features (a bank and a retailer)

<details>
<summary>Show answer</summary>

**D.** Horizontal: same features, different samples (several hospitals). Vertical: same samples, different features (a bank and a retailer)

Other axes: cross-silo (few stable organizations) vs. cross-device (many devices), and central coordinator vs. decentralized.

<sub>Section: Federated AI &amp; AI Spaces · id f4 · Booklet section: 5.2</sub>

</details>

### 12. REST API vs. RESTful API?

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

### 13. Which statement about the Management API version is correct for current EDC?

- **A.** v3 is the current version; v4 was withdrawn again
- **B.** v4 is deprecated; v5 is the current version
- **C.** v1 is the only version; there is no versioning in the path
- **D.** v3 logs a deprecation notice; v4 is the current version

<details>
<summary>Show answer</summary>

**D.** v3 logs a deprecation notice; v4 is the current version

The transfer samples we ran used /management/v3 with EDC 0.18.1 and logged a deprecation warning; the policy sample from the current repository used v4 with EDC 1.0.0-RC8.

<sub>Section: EDC in Practice · id e15 · Booklet section: 3.8.2, 3.8.6</sub>

</details>

### 14. Which three things does a communication protocol define?

- **A.** Syntax (message format), semantics (meaning and required reaction) and timing/sequencing
- **B.** The programming language, the operating system and the hardware of both endpoints of the connection
- **C.** The encryption algorithm, the key length and the certificate authority to be used
- **D.** The database schema, the query language and the transaction isolation level

<details>
<summary>Show answer</summary>

**A.** Syntax (message format), semantics (meaning and required reaction) and timing/sequencing

Format, meaning, order — including what happens on delay, loss or duplication.

<sub>Section: Networks &amp; Protocols · id n1 · Booklet section: 2.2</sub>

</details>

### 15. What is DeFedOblivio?

- **A.** A protocol by the Eclipse Foundation for the signalling between the control plane and the data plane during a consumer-pull data transfer process
- **B.** A benchmark by the University of Tokyo that measures how quickly a federated retrieval system answers across many separate vector databases
- **C.** A framework by Fujitsu and Fraunhofer ISST for decentralized federated unlearning: one participant's contribution can be removed from the model
- **D.** A credential format by IDSA with which a participant proves its membership in a data space to the connectors of all other participants

<details>
<summary>Show answer</summary>

**C.** A framework by Fujitsu and Fraunhofer ISST for decentralized federated unlearning: one participant's contribution can be removed from the model

Per the project page the model reverts to the state before that participant joined and is retrained from there. Shown at Hannover Messe 2026.

<sub>Section: Federated AI &amp; AI Spaces · id f7 · Booklet section: 5.2</sub>

</details>

### 16. How does a verifier find a participant's Credential Service in DCP?

- **A.** From a service entry of type 'CredentialService' in the participant's DID document
- **B.** From the 'service' list of the catalog that the participant's connector publishes
- **C.** From a central registry of Credential Services operated by the dataspace authority
- **D.** From the subjectAltName field of the TLS certificate of the participant's connector

<details>
<summary>Show answer</summary>

**A.** From a service entry of type 'CredentialService' in the participant's DID document

The serviceEndpoint is the base URL of the Credential Service.

<sub>Section: Data Spaces, DSP &amp; EDC · id ds27 · Booklet section: 3.6.3</sub>

</details>

### 17. According to 'AI Spaces', which areas need standardization at the interaction layer?

- **A.** Agent communication protocols, semantic frameworks, policy languages, and trust and identity infrastructure
- **B.** Programming languages, operating systems, container runtimes, and continuous integration pipelines of all participants
- **C.** Model architectures, training hyperparameters, GPU hardware, and the format of model weight files
- **D.** Database products, storage formats, query languages, and backup procedures of the participants

<details>
<summary>Show answer</summary>

**A.** Agent communication protocols, semantic frameworks, policy languages, and trust and identity infrastructure

Without interoperability at this layer, the network effects of AI Spaces cannot be realized.

<sub>Section: The Role &amp; Research · id c14 · Booklet section: 5.5.2</sub>

</details>

### 18. When is a JSONB column appropriate?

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

### 19. In the TLS capture we searched for the API key and 'Bremsscheibe' in the raw packets. Result and reason?

- **A.** Found, because TLS encrypts only headers
- **B.** Found, because loopback traffic is never encrypted
- **C.** 0 matches, because TLS encrypted the HTTP content
- **D.** 0 matches, because the request failed

<details>
<summary>Show answer</summary>

**C.** 0 matches, because TLS encrypted the HTTP content

Without TLS both strings were readable in plain text. With TLS 1.3 (AES-256-GCM) nothing was readable.

<sub>Section: Networks &amp; Protocols · id n13 · Booklet section: 2.6.2</sub>

</details>

### 20. Which of these is a constraint?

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

### 21. Which of these is metadata?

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

### 22. EDC rejected our policy with a 'purpose' constraint. What is the proper solution in a real project?

- **A.** Write an EDC extension that binds 'purpose' to a policy scope and registers a policy function that evaluates it
- **B.** Rename the constraint to 'location', because EDC only accepts the operand names used in its samples
- **C.** Remove every policy from the offer, because EDC does not support any constraints inside the policies of contract definitions
- **D.** Send the purpose in an HTTP header, because the data plane evaluates the request headers instead of the ODRL policies

<details>
<summary>Show answer</summary>

**A.** Write an EDC extension that binds 'purpose' to a policy scope and registers a policy function that evaluates it

The error said the left operand was not bound to any scopes and not bound to any functions.

<sub>Section: Engineering, Research &amp; the Case · id g16 · Booklet section: 7.2 step 5, 3.8.4</sub>

</details>

### 23. Which are the three patterns of cross-organizational AI collaboration in the 'AI Spaces' paper?

- **A.** Data marketplaces (selling datasets), model marketplaces (selling models), and agent marketplaces (selling agent services)
- **B.** Centralized model training in a shared data lake, batch inference in the cloud, and human-in-the-loop review of all results before they are released
- **C.** Supervised model development, unsupervised inter-organizational clustering, and reinforcement learning between agents
- **D.** Collaborative model development (federated learning), inter-organizational model inference (e.g. F-RAG), autonomous agent collaboration

<details>
<summary>Show answer</summary>

**D.** Collaborative model development (federated learning), inter-organizational model inference (e.g. F-RAG), autonomous agent collaboration

Management Summary of the paper: collaborative model development, inter-organizational model inference, autonomous agent collaboration.

<sub>Section: The Role &amp; Research · id c6 · Booklet section: 5.1</sub>

</details>

### 24. Surrogate key vs. natural (business) key?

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

### 25. In tcpdump output, what do the flags [P.] and [F.] mean?

- **A.** [P.] = connection paused by the receiver; [F.] = flow control window is full
- **B.** [P.] = payload is encrypted with TLS; [F.] = final segment of the handshake
- **C.** [P.] = PSH+ACK (data delivered now); [F.] = FIN+ACK (closing the connection)
- **D.** [P.] = packet lost and retransmitted; [F.] = fragment of a larger IP packet

<details>
<summary>Show answer</summary>

**C.** [P.] = PSH+ACK (data delivered now); [F.] = FIN+ACK (closing the connection)

[S] SYN, [S.] SYN-ACK, [.] ACK, [P.] data push, [F.] FIN.

<sub>Section: Networks &amp; Protocols · id n16 · Booklet section: 2.4</sub>

</details>

### 26. Why can auto-generated IDs (IDENTITY/SERIAL) have gaps?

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

### 27. Which three roles does the MCP architecture define?

- **A.** Issuer (signs tool definitions), holder (stores them) and verifier (checks them before the model may call a tool) during a session
- **B.** Host (the AI application), client (one connection per server, inside the host) and server (exposes tools, resources, prompts)
- **C.** Provider (offers tools), consumer (calls tools) and broker (matches providers and consumers of tools at runtime)
- **D.** Planner (decomposes the task), executor (runs the tools) and critic (reviews the results before the answer)

<details>
<summary>Show answer</summary>

**B.** Host (the AI application), client (one connection per server, inside the host) and server (exposes tools, resources, prompts)

The host enforces security policies and user consent.

<sub>Section: LLMs, Agents, MCP &amp; RAG · id a13 · Booklet section: 4.5</sub>

</details>

### 28. PUT vs. PATCH?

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

### 29. Authentication vs. authorization?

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

### 30. Which of these is NOT strictly part of a data model, but of the interface (API) specification that exposes it?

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

### 31. What is a hallucination?

- **A.** A refusal to answer because the question violates the provider's usage policies
- **B.** An answer that is correct but phrased so vaguely that it is useless in practice
- **C.** A timeout that happens when the requested output exceeds the context window
- **D.** A fluent, plausible-sounding answer that is not supported by facts or sources

<details>
<summary>Show answer</summary>

**D.** A fluent, plausible-sounding answer that is not supported by facts or sources

Mitigations: grounding in retrieved sources, citations, instructions to say 'I don't know', verification by tools.

<sub>Section: LLMs, Agents, MCP &amp; RAG · id a4 · Booklet section: 4.2, 4.6</sub>

</details>

### 32. Which steps does the design science research process (Peffers et al., 2007) have?

- **A.** Write the paper, choose a conference, build a prototype, look for a suitable problem, define objectives, submit the paper
- **B.** Plan the sprint, hold the daily meeting, review the code, merge the branch, release the version, start again
- **C.** Identify the problem, define objectives, design and build an artefact, demonstrate it, evaluate it, communicate the results
- **D.** Collect the data, clean the data, train a model, tune the hyperparameters, deploy the model, monitor the model in production

<details>
<summary>Show answer</summary>

**C.** Identify the problem, define objectives, design and build an artefact, demonstrate it, evaluate it, communicate the results

A typical paper follows the same order: problem, related work, requirements, design, implementation, evaluation, limitations.

<sub>Section: Engineering, Research &amp; the Case · id g13 · Booklet section: 6.8, 7.2 step 9</sub>

</details>

### 33. What is an EDR (Endpoint Data Reference) in a consumer-pull transfer?

- **A.** The signed contract agreement that both connectors store when a negotiation is finalized with the FINALIZED event message
- **B.** The data address the consumer receives when the transfer starts: the data plane endpoint plus an authorization token
- **C.** The catalog entry of a dataset, including its offer and the available distributions
- **D.** The report a connector sends to the dataspace authority after each completed transfer

<details>
<summary>Show answer</summary>

**B.** The data address the consumer receives when the transfer starts: the data plane endpoint plus an authorization token

Real output: endpoint http://localhost:19291/public, authType bearer, authorization eyJ… (a JWT).

<sub>Section: EDC in Practice · id e8 · Booklet section: 3.8.6</sub>

</details>

### 34. Which group consists only of W3C standards used in data spaces?

- **A.** DCAT, ODRL, DIDs, Verifiable Credentials and JSON-LD
- **B.** OPC UA, the Asset Administration Shell, MQTT, AMQP and Kafka
- **C.** HTTP, TLS, JWT, OAuth 2.0 and DNS
- **D.** DSP, DCP, EDC, MVD and the Data Plane Signaling protocol

<details>
<summary>Show answer</summary>

**A.** DCAT, ODRL, DIDs, Verifiable Credentials and JSON-LD

The second group is IETF, the third industrial and messaging technology, the fourth Eclipse specifications and software.

<sub>Section: Engineering, Research &amp; the Case · id g14 · Booklet section: 6.7</sub>

</details>

### 35. Which is the short 'happy path' of the DSP contract negotiation state machine?

- **A.** VERIFIED → AGREED → REQUESTED → FINALIZED
- **B.** REQUESTED → STARTED → SUSPENDED → COMPLETED
- **C.** REQUESTED → AGREED → VERIFIED → FINALIZED
- **D.** OFFERED → STARTED → COMPLETED

<details>
<summary>Show answer</summary>

**C.** REQUESTED → AGREED → VERIFIED → FINALIZED

C: ContractRequestMessage, P: ContractAgreementMessage, C: ContractAgreementVerificationMessage, P: ContractNegotiationEventMessage(FINALIZED). Our trace showed exactly this.

<sub>Section: Data Spaces, DSP &amp; EDC · id ds6 · Booklet section: 3.5.2</sub>

</details>

### 36. Which address belongs to which layer?

- **A.** Port → application, IP address → transport, MAC address → internet
- **B.** MAC address → transport, port → internet, IP address → link
- **C.** IP address → transport, MAC address → internet, port → link
- **D.** Port → transport, IP address → internet, MAC address → link

<details>
<summary>Show answer</summary>

**D.** Port → transport, IP address → internet, MAC address → link

In our capture: 127.0.0.1 (IP), port 8000 (server) and 60514 (client ephemeral port).

<sub>Section: Networks &amp; Protocols · id n4 · Booklet section: 2.3, 2.4</sub>

</details>

### 37. What does JSON-LD add to plain JSON?

- **A.** A schema language that defines data types and required fields, replacing JSON Schema
- **B.** A binary encoding that makes documents smaller and faster to parse than normal JSON text in a browser
- **C.** An @context that links keys to shared vocabulary definitions, so meaning travels with the data
- **D.** A digital signature block that proves who created the document and that it is unchanged

<details>
<summary>Show answer</summary>

**C.** An @context that links keys to shared vocabulary definitions, so meaning travels with the data

JSON-LD = JSON + Linked Data. The Dataspace Protocol uses it for its messages.

<sub>Section: Data, Information &amp; Models · id d11 · Booklet section: 1.7</sub>

</details>

### 38. Why does the paper say communication encryption alone is insufficient between organizations' agents?

- **A.** Encrypted messages cannot be written to an audit log, so nobody could inspect them after an incident has occurred
- **B.** Confidential information can still be inferred from the content of the agents' interactions themselves
- **C.** TLS certificates expire too quickly for negotiations between agents, which can last several days in a real supply chain
- **D.** Agents cannot perform a TLS handshake because they have no domain name of their own

<details>
<summary>Show answer</summary>

**B.** Confidential information can still be inferred from the content of the agents' interactions themselves

Encryption protects the channel, not what the counterpart learns from the messages it legitimately receives.

<sub>Section: Federated AI &amp; AI Spaces · id f15 · Booklet section: 5.4</sub>

</details>

### 39. '42' alone vs. '42 front brake discs ready to ship in warehouse A at 08:00'. Which is correct?

- **A.** The first is metadata; the second is data because it contains more than one value
- **B.** The first is information; the second is knowledge because a time stamp was added
- **C.** The first is data; the second is information because context and meaning were added
- **D.** Both are data; information only exists once a human has read and understood a value

<details>
<summary>Show answer</summary>

**C.** The first is data; the second is information because context and meaning were added

Data becomes information when context (what, where, when) gives it meaning.

<sub>Section: Data, Information &amp; Models · id d2 · Booklet section: 1.2</sub>

</details>

### 40. What is SERIAL in PostgreSQL?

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

### 41. Which three kinds of data make a system observable?

- **A.** Logs, metrics and traces
- **B.** Tokens, chunks and embeddings
- **C.** Assets, policies and contracts
- **D.** Images, containers and volumes

<details>
<summary>Show answer</summary>

**A.** Logs, metrics and traces

OpenTelemetry is the common standard for collecting them. In our EDC run the connector log was the most complete source for the intermediate states of a negotiation.

<sub>Section: Engineering, Research &amp; the Case · id g10 · Booklet section: 6.5</sub>

</details>

### 42. Over what does a typical DNS query travel?

- **A.** TCP, port 443
- **B.** TLS, port 8443
- **C.** UDP, port 53
- **D.** HTTP, port 80

<details>
<summary>Show answer</summary>

**C.** UDP, port 53

DNS resolves the host name to an IP address before the TCP connection starts (TCP 53 is used for large responses).

<sub>Section: Networks &amp; Protocols · id n8 · Booklet section: 2.5</sub>

</details>

### 43. Which organization maintains EDC, the Dataspace Protocol and DCP today?

- **A.** The World Wide Web Consortium (W3C)
- **B.** The Eclipse Foundation (Eclipse Dataspace Working Group)
- **C.** The Gaia-X Association for Data and Cloud
- **D.** The International Data Spaces Association (IDSA)

<details>
<summary>Show answer</summary>

**B.** The Eclipse Foundation (Eclipse Dataspace Working Group)

DSP versions up to 2024-1 were published by IDSA and then contributed to Eclipse. DCAT, ODRL, DIDs and Verifiable Credentials are W3C standards that these build on.

<sub>Section: Data Spaces, DSP &amp; EDC · id ds26 · Booklet section: 3.5, 6.7</sub>

</details>

### 44. Which HTTP methods are idempotent?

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

### 45. What is the correct order of a basic RAG pipeline?

- **A.** Index raw documents → build the prompt → generate → embed the answer → retrieve top-k → chunk the result
- **B.** Chunk documents → embed → index → (at query time) embed the question → retrieve top-k → build prompt with sources → generate
- **C.** Embed the question → fine-tune the model on the nearest documents → generate → chunk the answer → build the index
- **D.** Generate a draft answer → chunk the answer → embed the chunks → retrieve documents that match → index them for later

<details>
<summary>Show answer</summary>

**B.** Chunk documents → embed → index → (at query time) embed the question → retrieve top-k → build prompt with sources → generate

The first three steps happen offline (indexing); the rest per question.

<sub>Section: LLMs, Agents, MCP &amp; RAG · id a18 · Booklet section: 4.6</sub>

</details>

### 46. What is the difference between the first two collaboration patterns of 'AI Spaces'?

- **A.** Collaborative model development shares raw training data in a common data lake; inter-organizational inference shares the trained model weights with all participants
- **B.** Collaborative model development improves a model jointly (training, e.g. federated learning); inter-organizational inference lets a model access distributed sovereign data at inference time
- **C.** Collaborative model development is used for language models only; inter-organizational inference is used for image and sensor models in manufacturing
- **D.** Collaborative model development is done by humans who review each other's models; inter-organizational inference is done by agents that negotiate prices for model usage on a shared marketplace platform

<details>
<summary>Show answer</summary>

**B.** Collaborative model development improves a model jointly (training, e.g. federated learning); inter-organizational inference lets a model access distributed sovereign data at inference time

Training time versus inference time. Federated RAG belongs to the second pattern.

<sub>Section: The Role &amp; Research · id c17 · Booklet section: 5.1</sub>

</details>

### 47. What does a status code in the 5xx range mean?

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

### 48. In our capture the client used port 60514 and the server port 8000. Why is the client port different on every run?

- **A.** It is the process id of the client program, which the operating system reuses as the TCP source port
- **B.** It is derived from the API key in the request, so each client application always gets its own port range
- **C.** It is assigned by the server during the TLS handshake and identifies the session; the server port changes too
- **D.** It is an ephemeral port chosen by the operating system for this connection; only the server port is fixed

<details>
<summary>Show answer</summary>

**D.** It is an ephemeral port chosen by the operating system for this connection; only the server port is fixed

A TCP connection is identified by source IP, source port, destination IP and destination port.

<sub>Section: Networks &amp; Protocols · id n19 · Booklet section: 2.4</sub>

</details>

### 49. At which layer does the Dataspace Protocol (DSP) operate?

- **A.** Link layer: it frames data between network cards
- **B.** Transport layer: it replaces TCP with its own handshake
- **C.** Internet layer: it routes packets between connectors
- **D.** Application layer: JSON-LD messages carried over HTTPS

<details>
<summary>Show answer</summary>

**D.** Application layer: JSON-LD messages carried over HTTPS

DSP messages such as ContractRequestMessage travel as HTTPS request bodies.

<sub>Section: Networks &amp; Protocols · id n17 · Booklet section: 2.2, 3.5</sub>

</details>

### 50. Why must the 'aud' claim of a self-issued ID token be the verifier's DID?

- **A.** So the token is valid only for that one recipient and cannot be reused against another party
- **B.** So the credential issuer knows to which verifier it has to send the presentation
- **C.** So the token can be cached and reused for all participants of the same dataspace
- **D.** So the verifier can use it as the key for decrypting the credentials inside the token

<details>
<summary>Show answer</summary>

**A.** So the token is valid only for that one recipient and cannot be reused against another party

Together with exp and jti this prevents replay. In our test a token reused a second time was rejected.

<sub>Section: Data Spaces, DSP &amp; EDC · id ds29 · Booklet section: 3.6.3</sub>

</details>

### 51. In our F-RAG demo the third organization did not answer. Why, and what happened?

- **A.** Its token had expired; the requester renewed the token and received the passages in a second attempt
- **B.** Its policy did not permit the stated purpose; the system continued with the passages of the other two providers
- **C.** Its index was empty; it returned zero scores and was then removed from the dataspace by the requester
- **D.** Its server was offline; the whole query failed and had to be repeated by the requester after a timeout of thirty seconds

<details>
<summary>Show answer</summary>

**B.** Its policy did not permit the stated purpose; the system continued with the passages of the other two providers

Data owners decide per request. A federated system has to work with partial answers.

<sub>Section: Federated AI &amp; AI Spaces · id f12 · Booklet section: 5.3</sub>

</details>

### 52. A policy says 'use only for production planning'. What can the provider's connector technically guarantee after the data has been delivered?

- **A.** Everything: the connector can remotely delete the data as soon as the consumer uses it for another purpose
- **B.** Nothing at all, not even access control; policies in data spaces are documentation without technical effect
- **C.** Compliance is certain, because the consumer's connector refuses to pass data to any other application
- **D.** Not much by itself: usage after delivery relies on enforcement in the consumer's systems, contracts, audits and trust

<details>
<summary>Show answer</summary>

**D.** Not much by itself: usage after delivery relies on enforcement in the consumer's systems, contracts, audits and trust

Access control (before release) is technically enforceable by the provider. Usage control (after release) is the hard, open problem — the topic of policy-enforcement research in dataspaces.

<sub>Section: Data Spaces, DSP &amp; EDC · id ds22 · Booklet section: 3.7</sub>

</details>

### 53. What is Digital Rehearsal?

- **A.** Training the agents on recordings of human negotiators until they imitate the behaviour of these negotiators convincingly enough
- **B.** Repeating the same negotiation in production several times and keeping the delivery plan that was accepted most often by the partners
- **C.** Simulating the collaborating agents in a virtual environment to assess outcomes under scenarios such as demand shifts, before real deployment
- **D.** Replaying the audit log after an incident in order to find out which agent disclosed the confidential information of its company

<details>
<summary>Show answer</summary>

**C.** Simulating the collaborating agents in a virtual environment to assess outcomes under scenarios such as demand shifts, before real deployment

It answers the third constraint: trial and error in live operations is not acceptable.

<sub>Section: Federated AI &amp; AI Spaces · id f16 · Booklet section: 5.4</sub>

</details>

### 54. What does a TLS 1.3 handshake achieve?

- **A.** Replaces the TCP handshake and assigns a new IP address to the client for the session
- **B.** Authenticates the server via its certificate and agrees on session keys for encryption and integrity, in one round trip
- **C.** Proves which company operates the client and which usage policies it has accepted so far
- **D.** Authenticates the client via its password and compresses the HTTP headers, in two round trips for every new connection it opens

<details>
<summary>Show answer</summary>

**B.** Authenticates the server via its certificate and agrees on session keys for encryption and integrity, in one round trip

ClientHello / ServerHello + Certificate + CertificateVerify + Finished. TCP still runs underneath.

<sub>Section: Networks &amp; Protocols · id n9 · Booklet section: 2.6.2</sub>

</details>

### 55. Which fields must a DSP Agreement contain?

- **A.** the dataset itself, a checksum and the transfer format
- **B.** target (the dataset), assigner, assignee and timestamp, plus the agreed rules
- **C.** the consumer's credentials, its API key and its callback address
- **D.** price, currency, payment terms and the period of notice

<details>
<summary>Show answer</summary>

**B.** target (the dataset), assigner, assignee and timestamp, plus the agreed rules

Our agreement: target inventory-api, assigner did:web:supplier-a.example, assignee did:web:carmaker-b.example.

<sub>Section: Data Spaces, DSP &amp; EDC · id ds31 · Booklet section: 3.5.2</sub>

</details>

### 56. The EDR token decoded to header {alg: RS256} and payload {iss: provider, aud: consumer, sub: provider, iat, jti}. What does this tell you?

- **A.** It is a self-issued ID token of the consumer; the consumer signed it and the provider verifies it via the consumer's DID document and its public key
- **B.** It is a membership credential from the dataspace authority; it proves that the consumer belongs to the dataspace
- **C.** It is a JWT signed by the provider with an asymmetric key and issued for this consumer; the provider's data plane verifies it on every request
- **D.** It is an opaque random string; the data plane looks it up in a table and no cryptography is involved in checking it

<details>
<summary>Show answer</summary>

**C.** It is a JWT signed by the provider with an asymmetric key and issued for this consumer; the provider's data plane verifies it on every request

A wrong token got 403 in our run. In the simulation a pull after the provider had terminated the transfer got 403 as well.

<sub>Section: EDC in Practice · id e9 · Booklet section: 3.8.6, 2.11</sub>

</details>

### 57. Why should automatic retries be limited to idempotent operations?

- **A.** Retries are only possible for requests without a body, and a POST request always has a body
- **B.** Servers reject every repeated request that does not carry an idempotency flag in the header of its TLS record
- **C.** Repeating a non-idempotent request such as POST may perform the action twice, e.g. create a duplicate
- **D.** Idempotent requests are the only ones that travel over TCP and can therefore be sent again

<details>
<summary>Show answer</summary>

**C.** Repeating a non-idempotent request such as POST may perform the action twice, e.g. create a duplicate

Resilience patterns: timeout, retry with increasing delay, circuit breaker.

<sub>Section: Engineering, Research &amp; the Case · id g4 · Booklet section: 6.1, 2.8</sub>

</details>

### 58. In our proposal-response demo, what did the carrier agents reveal to the shipper?

- **A.** Only accept or reject plus a coarse satisfaction level; capacities and costs stayed private, and a plan was agreed in two rounds
- **B.** Their complete order books, which the shipper stored in its own database for future planning rounds
- **C.** Nothing at all; the shipper tried random allocations until none of the three carriers reported an error
- **D.** Their exact capacities and costs, from which the shipper computed the cheapest possible allocation in one single step without any negotiation

<details>
<summary>Show answer</summary>

**A.** Only accept or reject plus a coarse satisfaction level; capacities and costs stayed private, and a plan was agreed in two rounds

A teaching example of minimal disclosure. It is not the algorithm of the paper or of Fujitsu.

<sub>Section: Federated AI &amp; AI Spaces · id f24 · Booklet section: 5.4</sub>

</details>

### 59. Which definition creates a composite primary key?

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

### 60. The connector logs showed states such as REQUESTING, AGREEING, VERIFYING and FINALIZING. What are they?

- **A.** Error states that show a message was rejected and the negotiation will be terminated shortly
- **B.** EDC-internal intermediate states (a message is being sent and not yet acknowledged); they are not part of the DSP state machine
- **C.** Additional states of the DSP specification that every connector must expose to its counterparty during every contract negotiation
- **D.** States of the data plane that describe the progress of the data transfer in percent

<details>
<summary>Show answer</summary>

**B.** EDC-internal intermediate states (a message is being sent and not yet acknowledged); they are not part of the DSP state machine

DSP defines REQUESTED, OFFERED, ACCEPTED, AGREED, VERIFIED, FINALIZED, TERMINATED.

<sub>Section: EDC in Practice · id e6 · Booklet section: 3.8.5</sub>

</details>

### 61. What are the states of the DSP transfer process?

- **A.** REQUESTED, OFFERED, ACCEPTED, AGREED, VERIFIED, FINALIZED
- **B.** OPEN, NEGOTIATING, TRANSFERRING, CLOSED, FAILED
- **C.** INITIAL, PROVISIONING, RUNNING, DEPROVISIONED
- **D.** REQUESTED, STARTED, SUSPENDED, COMPLETED, TERMINATED

<details>
<summary>Show answer</summary>

**D.** REQUESTED, STARTED, SUSPENDED, COMPLETED, TERMINATED

A suspended transfer can be started again. COMPLETED and TERMINATED are terminal.

<sub>Section: Data Spaces, DSP &amp; EDC · id ds10 · Booklet section: 3.5.3</sub>

</details>

### 62. In the policy sample the offer required 'location eq eu'. What happened when the consumer's region was 'us'?

- **A.** The agreement was created, but the data plane answered every request with 403
- **B.** The catalog request failed with 401 because the credential could not be verified
- **C.** The negotiation ended TERMINATED: 'Policy in scope contract.negotiation not fulfilled'
- **D.** The negotiation stayed in REQUESTED until a human approved it at the provider

<details>
<summary>Show answer</summary>

**C.** The negotiation ended TERMINATED: 'Policy in scope contract.negotiation not fulfilled'

With region 'eu' the same request reached FINALIZED.

<sub>Section: EDC in Practice · id e12 · Booklet section: 3.8.4</sub>

</details>

### 63. Does the Dataspace Protocol itself move the data?

- **A.** Yes. The Transfer Process Protocol defines its own wire format for files and streams that every connector must implement
- **B.** Only partly. Datasets below a size limit travel in protocol messages; larger ones use a separate data transfer protocol
- **C.** No. It governs catalog, agreement and the start/end of transfers; the actual data moves over a separate data transfer protocol (data plane)
- **D.** Yes. The data is embedded in the ContractAgreementMessage, so that agreement and delivery always happen together in one step for the consumer

<details>
<summary>Show answer</summary>

**C.** No. It governs catalog, agreement and the start/end of transfers; the actual data moves over a separate data transfer protocol (data plane)

The spec: 'This specification does not cover the data transfer as such.' Wire protocols can be HTTP, S3, Kafka, etc.

<sub>Section: Data Spaces, DSP &amp; EDC · id ds5 · Booklet section: 3.5.4</sub>

</details>

### 64. What is the agent loop?

- **A.** Retrain the model on the results of its own answers after every conversation to improve it
- **B.** Send the same prompt to the model several times and keep the answer that occurs most often among all of the collected responses
- **C.** Split a long document into chunks and ask the model the same question about every chunk
- **D.** Call the model; if it requests tools, execute them and append the results; repeat until the model answers without tool calls

<details>
<summary>Show answer</summary>

**D.** Call the model; if it requests tools, execute them and append the results; repeat until the model answers without tool calls

In code: while True → messages.create → if stop_reason == 'end_turn': break → run tools → append tool_result.

<sub>Section: LLMs, Agents, MCP &amp; RAG · id a7 · Booklet section: 4.4</sub>

</details>

### 65. Why do systems with a language model need evaluations (evals) in addition to classic tests?

- **A.** One successful run already proves correctness, because a model always gives the same answer to the same input
- **B.** Language models cannot be tested at all, so every single answer has to be approved by a human reviewer before it is shown to anyone
- **C.** Model output is not deterministic, so behaviour is measured as a success rate over a set of tasks with expected outcomes
- **D.** Unit tests are forbidden for systems with tools, because tools change the state of external systems when called

<details>
<summary>Show answer</summary>

**C.** Model output is not deterministic, so behaviour is measured as a success rate over a set of tasks with expected outcomes

For this booklet only single functional runs were made, not a statistical evaluation.

<sub>Section: Engineering, Research &amp; the Case · id g6 · Booklet section: 6.2, 7.2 step 6</sub>

</details>

### 66. What is the idea of Optimization under Incomplete Information?

- **A.** Each agent keeps its constraints and objectives internal; a system-level decision emerges from exchanging only minimal information
- **B.** All agents upload their constraints to one central solver, which computes the global optimum and then returns each agent's share of it
- **C.** Agents guess the missing information with a language model and then treat these guesses as confirmed facts
- **D.** The agent that holds the most data decides alone and then informs the other agents about the plan that they have to follow from now on

<details>
<summary>Show answer</summary>

**A.** Each agent keeps its constraints and objectives internal; a system-level decision emerges from exchanging only minimal information

In the pharmaceutical use case shipper and carrier agents exchanged only minimal information, such as proposal satisfaction and acceptance status.

<sub>Section: Federated AI &amp; AI Spaces · id f17 · Booklet section: 5.4</sub>

</details>

### 67. In tool calling, who executes the tool?

- **A.** The LLM provider: its servers call the customer's internal systems directly with the credentials stored in the prompt by the application's developer
- **B.** The model: it runs the function inside its own sandbox and returns only the final result to the application as text
- **C.** The user: the model shows the function call in the chat and the user must copy it into a terminal and run it
- **D.** The application: the model only outputs a structured request (tool name + JSON arguments), the application runs it and returns the result

<details>
<summary>Show answer</summary>

**D.** The application: the model only outputs a structured request (tool name + JSON arguments), the application runs it and returns the result

In the Messages API: the response has stop_reason 'tool_use' with tool_use blocks; the app sends back tool_result blocks with matching tool_use_id.

<sub>Section: LLMs, Agents, MCP &amp; RAG · id a5 · Booklet section: 4.3</sub>

</details>

### 68. What is the context window?

- **A.** The number of previous conversations with the same user that the model remembers permanently
- **B.** The period of time between the model's training cutoff and today, during which its knowledge is out of date and cannot be fully trusted
- **C.** The part of the user interface in which the conversation with the model is displayed and can be scrolled
- **D.** The maximum amount of tokens (instructions, conversation, documents, tool results) the model can take into account in one request

<details>
<summary>Show answer</summary>

**D.** The maximum amount of tokens (instructions, conversation, documents, tool results) the model can take into account in one request

Anything outside the context window does not exist for the model in that request.

<sub>Section: LLMs, Agents, MCP &amp; RAG · id a2 · Booklet section: 4.2</sub>

</details>

### 69. On what does HTTP/3 run?

- **A.** SMTP
- **B.** Raw IP without transport
- **C.** QUIC over UDP
- **D.** TCP with TLS 1.2

<details>
<summary>Show answer</summary>

**C.** QUIC over UDP

HTTP/1.1 and HTTP/2 use TCP; HTTP/3 uses QUIC, which runs over UDP.

<sub>Section: Networks &amp; Protocols · id n14 · Booklet section: 2.4, 2.8</sub>

</details>

### 70. What is the order of the DIKW hierarchy from bottom to top?

- **A.** Data → Knowledge → Information → Wisdom
- **B.** Wisdom → Knowledge → Information → Data
- **C.** Information → Data → Knowledge → Wisdom
- **D.** Data → Information → Knowledge → Wisdom

<details>
<summary>Show answer</summary>

**D.** Data → Information → Knowledge → Wisdom

Data is the base; adding context gives information; understanding and applying it gives knowledge, then wisdom.

<sub>Section: Data, Information &amp; Models · id d3 · Booklet section: 1.2</sub>

</details>

### 71. What is a policy function in EDC?

- **A.** A prompt template with which a language model decides whether a participant fulfils a constraint
- **B.** A JSON Schema against which every ODRL policy is validated when it is created via the Management API
- **C.** Code bound to a constraint's leftOperand (e.g. 'location') that evaluates the constraint against the participant's claims
- **D.** A stored procedure in the connector's database that filters assets according to the policy's constraints of each offer in the catalog

<details>
<summary>Show answer</summary>

**C.** Code bound to a constraint's leftOperand (e.g. 'location') that evaluates the constraint against the participant's claims

Without a function for an operand the engine cannot enforce that constraint. Our Python POLICY_FUNCTIONS table mirrors this idea.

<sub>Section: EDC in Practice · id e14 · Booklet section: 3.8.4</sub>

</details>

### 72. Which task is listed FIRST in the job ad?

- **A.** Project management &amp; acquisition: writing funding proposals, planning budgets and coordinating the consortium partners of publicly funded projects
- **B.** Machine learning research: training foundation models on industrial data sets and publishing benchmark results at AI conferences
- **C.** AI technologies &amp; software architecture: working with AI agents and designing concepts, information models and architectures for data ecosystems
- **D.** Operations &amp; infrastructure: running the institute's Kubernetes clusters, monitoring connectors in production and handling on-call incidents

<details>
<summary>Show answer</summary>

**C.** AI technologies &amp; software architecture: working with AI agents and designing concepts, information models and architectures for data ecosystems

"KI-Technologien &amp; Softwarearchitektur: Du beschäftigst Dich mit aktuellen Technologien rund um KI-Agenten und entwickelst technische Konzepte, Informationsmodelle, Architekturen ..."

<sub>Section: The Role &amp; Research · id c2 · Booklet section: 0.1, Appendix B</sub>

</details>

### 73. Why are control plane and data plane (or, in the thesis, application service and model service) separated?

- **A.** Licensing reasons: open-source code may not be linked with any code that moves, transforms or otherwise processes data
- **B.** Different resource needs and independent scaling: decision logic and heavy data or model work need not grow together
- **C.** Legal reasons: data protection law forbids running two different functions inside one and the same operating-system process
- **D.** Naming reasons: each service needs a DNS name of its own so that TLS certificates can be issued

<details>
<summary>Show answer</summary>

**B.** Different resource needs and independent scaling: decision logic and heavy data or model work need not grow together

The same reasoning applies to both systems, which makes the thesis a good bridge in an interview.

<sub>Section: Engineering, Research &amp; the Case · id g2 · Booklet section: 6.1, 3.8.1</sub>

</details>

### 74. Which two research challenges does section 6.1 of the paper name?

- **A.** Predicting which databases probably hold relevant data, and re-ranking results from heterogeneous sources (e.g. different embedding spaces)
- **B.** Replacing HTTP by a binary protocol, and removing TLS in order to lower the latency of every single request that an agent sends
- **C.** Training one embedding model for all participants, and storing all of the resulting vectors centrally with the dataspace authority
- **D.** Reducing the size of JSON-LD contexts, and compressing ODRL policies so that they can be transported over slow industrial networks

<details>
<summary>Show answer</summary>

**A.** Predicting which databases probably hold relevant data, and re-ranking results from heterogeneous sources (e.g. different embedding spaces)

The first reduces remote queries; the second is needed because every provider indexes its data differently.

<sub>Section: Federated AI &amp; AI Spaces · id f22 · Booklet section: 5.6, 5.3</sub>

</details>

### 75. According to the official job ad (86134), which programming languages are asked for?

- **A.** Java and Kotlin
- **B.** Python and/or Java
- **C.** Python and C++
- **D.** Python and Java, both mandatory

<details>
<summary>Show answer</summary>

**B.** Python and/or Java

The ad says: "Gute Kenntnisse in der Softwareentwicklung und Erfahrung mit einer oder mehreren Programmiersprachen, insbesondere Python und/oder Java". Python alone can be enough.

<sub>Section: The Role &amp; Research · id c1 · Booklet section: 0.1</sub>

</details>

### 76. Which status code should a successful POST that created a resource return?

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

### 77. Which three constraints does the paper name for multi-agent collaboration across organizations?

- **A.** Information sharing cannot be assumed, confidentiality and sovereignty are hard requirements, and decisions must be validated before deployment
- **B.** Network latency must stay below one second, tokens must be cheap, and every model must run on the local hardware of each company
- **C.** All agents must use the same language model, the same system prompt and the same set of tools in every participating company
- **D.** All inventory data must be published, all cost structures must be disclosed, and all contracts must be signed by hand before any exchange

<details>
<summary>Show answer</summary>

**A.** Information sharing cannot be assumed, confidentiality and sovereignty are hard requirements, and decisions must be validated before deployment

Section 7.1. Each constraint is answered by one technology of section 7.2.

<sub>Section: Federated AI &amp; AI Spaces · id f13 · Booklet section: 5.4</sub>

</details>

### 78. What is a dataspace according to the terminology used by the Dataspace Protocol (from ISO/IEC 20151)?

- **A.** A public blockchain on which datasets and usage contracts are stored permanently so that every transaction can be verified by anyone
- **B.** An environment enabling trusted data sharing between parties, based on an agreed governance framework, policies, semantic models, standardized protocols and services
- **C.** A central cloud platform into which all participants upload their data so that it can be queried from one place under a common access control list managed by the operator
- **D.** A distributed database that replicates every participant's datasets to all other participants to guarantee availability and consistency

<details>
<summary>Show answer</summary>

**B.** An environment enabling trusted data sharing between parties, based on an agreed governance framework, policies, semantic models, standardized protocols and services

EDC's documentation adds: there is no 'dataspace software'; a dataspace is a context between one or more participants that share data. Data stays with its owner.

<sub>Section: Data Spaces, DSP &amp; EDC · id ds2 · Booklet section: 3.3</sub>

</details>

### 79. How many data models can implement one information model?

- **A.** None directly; a data model must first be derived from the API specification, not from the information model
- **B.** At most one per organization, because two data models would make the stored data inconsistent
- **C.** Many, e.g. PostgreSQL tables, an Excel sheet and a JSON Schema can all implement the same information model
- **D.** Exactly one, because the information model already fixes tables, columns and data types unambiguously

<details>
<summary>Show answer</summary>

**C.** Many, e.g. PostgreSQL tables, an Excel sheet and a JSON Schema can all implement the same information model

One meaning, many implementations. That is why organizations can keep different databases yet agree on one shared information model.

<sub>Section: Data, Information &amp; Models · id d6 · Booklet section: 1.4, 1.5</sub>

</details>

### 80. Workflow vs. agent (Anthropic's 'Building effective agents')?

- **A.** Workflow: LLMs and tools orchestrated through predefined code paths. Agent: the model decides its own steps and tool usage dynamically
- **B.** Workflow: a system without tools that only generates text. Agent: a system that can call tools through a fixed sequence of steps
- **C.** Workflow: uses several models that vote on each step. Agent: uses exactly one model for the whole task without any code
- **D.** Workflow: runs on the provider's servers. Agent: runs on the customer's own infrastructure with its own copy of the model

<details>
<summary>Show answer</summary>

**A.** Workflow: LLMs and tools orchestrated through predefined code paths. Agent: the model decides its own steps and tool usage dynamically

Rule of thumb: use the simplest thing that works; agents trade predictability for flexibility.

<sub>Section: LLMs, Agents, MCP &amp; RAG · id a8 · Booklet section: 4.4</sub>

</details>

### 81. Which three institutional conditions does 'AI Spaces' name for sustainable operation?

- **A.** Central data storage, a single identity provider, and mandatory use of one foundation model
- **B.** Incentive design, technology standardization, quality management (AI Bill of Materials)
- **C.** Encryption in transit, encryption at rest, and regular penetration tests of all connectors
- **D.** Regulatory approval (AI Act), public funding, and an open-source licence for all models

<details>
<summary>Show answer</summary>

**B.** Incentive design, technology standardization, quality management (AI Bill of Materials)

The paper: incentive design, technology standardization (agent protocols, semantics, policy languages, identity), quality management centred on the AI BOM.

<sub>Section: The Role &amp; Research · id c7 · Booklet section: 5.5</sub>

</details>

### 82. How do MCP and the Dataspace Protocol relate?

- **A.** MCP is a profile of DSP for AI use cases: it reuses the catalog and negotiation messages and only adds a message type for tool calls
- **B.** They compete: both define how organizations negotiate contracts, and a system has to choose one of them. MCP is the newer and simpler alternative for new systems built today
- **C.** DSP runs inside MCP: connectors exchange their catalog and agreement messages as MCP tool calls between two language models
- **D.** They are complementary: MCP connects an AI application to tools; DSP governs catalog, contracts and transfers between organizations. An MCP server can wrap a connector

<details>
<summary>Show answer</summary>

**D.** They are complementary: MCP connects an AI application to tools; DSP governs catalog, contracts and transfers between organizations. An MCP server can wrap a connector

MCP has no notion of contract negotiation, usage policies or organizational credentials. DSP has no notion of models or tools.

<sub>Section: LLMs, Agents, MCP &amp; RAG · id a28 · Booklet section: 4.5, 4.7</sub>

</details>

### 83. Which design follows REST principles?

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

### 84. How does the job ad describe the department 'Industrial Data Systems'?

- **A.** It advises public authorities on smart-city strategies and mobility data platforms
- **B.** It researches technologies for sovereign data systems and the intelligent networking of companies
- **C.** It operates the institute's data centre and the IT services for all other departments of the institute
- **D.** It develops medical information systems and digital health applications for hospitals

<details>
<summary>Show answer</summary>

**B.** It researches technologies for sovereign data systems and the intelligent networking of companies

"… Abteilung »Industrial Data Systems«, in der wir an wegweisenden Technologien für souveräne Datensysteme und die intelligente Vernetzung von Unternehmen forschen."

<sub>Section: The Role &amp; Research · id c16 · Booklet section: 0.1</sub>

</details>

### 85. In which three ways is DCP decentralized?

- **A.** Three independent identity providers must confirm each login, so a single compromised provider is not enough
- **B.** Self-issued ID tokens, participants manage their own credentials and keys, and multiple trust anchors are possible
- **C.** Tokens, credentials and keys are replicated to all participants, so any participant can verify any other one
- **D.** Catalogs, agreements and data are each stored on a different blockchain, so no single ledger holds everything at once

<details>
<summary>Show answer</summary>

**B.** Self-issued ID tokens, participants manage their own credentials and keys, and multiple trust anchors are possible

No central identity provider is needed, which removes a single point of failure.

<sub>Section: Data Spaces, DSP &amp; EDC · id ds33 · Booklet section: 3.6.3</sub>

</details>

### 86. Which three parts does a technical standard typically have?

- **A.** A programming language, a compiler, and an operating system on which each implementation of the standard has to run
- **B.** A patent, a licence fee, and a certificate that every user of the standard has to renew with the body once a year
- **C.** The specification text, a reference implementation, and a compatibility test kit that checks whether implementations conform
- **D.** A logo, a marketing website, and a list of the companies that sponsor the standardization body financially every year

<details>
<summary>Show answer</summary>

**C.** The specification text, a reference implementation, and a compatibility test kit that checks whether implementations conform

The AI Spaces paper stresses investment in reference implementations and early engagement in standardization.

<sub>Section: Engineering, Research &amp; the Case · id g12 · Booklet section: 6.7</sub>

</details>

### 87. Which use case of the paper is an example of pattern 2 (inter-organizational inference with F-RAG)?

- **A.** New product development: organizations train models jointly and multi-agent systems manage the dependencies of the design
- **B.** Healthcare: each medical institution keeps control of its data while AI retrieves insights from several institutions
- **C.** Employee onboarding: a chatbot answers questions about holiday rules from the company's own handbook
- **D.** Pharmaceutical supply chain: shipper and carrier agents negotiate updated delivery plans with minimal disclosure of information

<details>
<summary>Show answer</summary>

**B.** Healthcare: each medical institution keeps control of its data while AI retrieves insights from several institutions

Supply chain is pattern 3, new product development patterns 1 and 3, smart buildings patterns 2 and 3.

<sub>Section: Federated AI &amp; AI Spaces · id f23 · Booklet section: 5.1, 5.3</sub>

</details>

### 88. How does the model know which tool result belongs to which tool call?

- **A.** Tool results must be returned in the alphabetical order of the tool names
- **B.** Each tool_result block carries the tool_use_id of the tool_use block it answers
- **C.** The model compares the content of each result with the arguments it sent
- **D.** Only one tool call per response is possible, so there is nothing to match

<details>
<summary>Show answer</summary>

**B.** Each tool_result block carries the tool_use_id of the tool_use block it answers

The id is generated by the model side ("toolu_...") and must be echoed back unchanged.

<sub>Section: LLMs, Agents, MCP &amp; RAG · id a26 · Booklet section: 4.3</sub>

</details>

### 89. Push vs. pull transfer?

- **A.** Push: the consumer uploads its request data to the provider. Pull: the provider downloads the consumer's credentials before it releases any data
- **B.** Push: the provider's data plane sends data to an endpoint given by the consumer. Pull: the consumer fetches from a provider endpoint using the address and token from the TransferStartMessage
- **C.** Push: no agreement is needed because the provider decides to send. Pull: an agreement is needed because the consumer starts the transfer
- **D.** Push: used for non-finite data such as streams. Pull: used for finite data such as files; the direction of the connection is the same in both cases, regardless of who operates the endpoint that receives the data

<details>
<summary>Show answer</summary>

**B.** Push: the provider's data plane sends data to an endpoint given by the consumer. Pull: the consumer fetches from a provider endpoint using the address and token from the TransferStartMessage

Finite vs. non-finite is a separate property: a file ends, a stream or API access continues until one side terminates.

<sub>Section: Data Spaces, DSP &amp; EDC · id ds12 · Booklet section: 3.5.3</sub>

</details>

### 90. In the pharmaceutical supply-chain use case, how does 'Optimization under Incomplete Information' work?

- **A.** One company's agent receives read access to the planning databases of all the others
- **B.** Each company uploads its complete cost data to a neutral optimizer that computes the plan
- **C.** Carriers publish their prices on a shared ledger and the cheapest offer wins automatically
- **D.** Agents exchange proposals and responses without disclosing detailed costs or constraints

<details>
<summary>Show answer</summary>

**D.** Agents exchange proposals and responses without disclosing detailed costs or constraints

The paper: supply-chain-wide solutions "through proposal–response exchanges without disclosing sensitive information such as detailed costs or constraints", protected by a Secure Inter-Agent Gateway.

<sub>Section: The Role &amp; Research · id c10 · Booklet section: 5.4</sub>

</details>

### 91. With the documented sample asset the final fetch returned 502 'Failed to contact backend service'. What does that mean?

- **A.** The consumer's connector was not running, so the provider could not deliver the start message
- **B.** The EDR token had expired, so the data plane rejected the request and asked for a new transfer
- **C.** The contract policy was not fulfilled, so the provider terminated the negotiation before the transfer
- **D.** Negotiation and transfer worked, but the provider's data plane could not reach the asset's backend URL

<details>
<summary>Show answer</summary>

**D.** Negotiation and transfer worked, but the provider's data plane could not reach the asset's backend URL

The data plane acts as a proxy to the backend named in the asset's dataAddress. With a reachable local backend the same flow returned 200.

<sub>Section: EDC in Practice · id e11 · Booklet section: 3.8.6</sub>

</details>

### 92. Why do chunks overlap in RAG?

- **A.** So that the same chunk is stored twice and the index survives the loss of one copy
- **B.** So that a fact which falls on a chunk boundary is still complete in at least one chunk
- **C.** So that every chunk has exactly the same number of words as the embedding model needs
- **D.** So that confidential passages are spread over two chunks and cannot be read alone

<details>
<summary>Show answer</summary>

**B.** So that a fact which falls on a chunk boundary is still complete in at least one chunk

Our chunks had 28 words with 8 words overlap. The complete sentence was in the second chunk, but with k = 2 that chunk was not retrieved.

<sub>Section: LLMs, Agents, MCP &amp; RAG · id a31 · Booklet section: 4.6</sub>

</details>

### 93. What is an ADR (architecture decision record)?

- **A.** A short record of one architecture decision: its context, the decision itself and its consequences
- **B.** A UML diagram that shows the states of an object and the transitions between them
- **C.** A test that checks whether a service still fulfils the contract of its REST interface after a change
- **D.** An automatic report that lists all dependencies of a build together with their versions and their licences

<details>
<summary>Show answer</summary>

**A.** A short record of one architecture decision: its context, the decision itself and its consequences

Other documentation tools: arc42 (document template), the C4 model (four diagram levels) and UML.

<sub>Section: Engineering, Research &amp; the Case · id g3 · Booklet section: 6.1</sub>

</details>

### 94. What is the order of the TCP/IP model layers from top to bottom?

- **A.** Link → Internet → Transport → Application
- **B.** Application → Internet → Transport → Link
- **C.** Application → Transport → Internet → Link
- **D.** Transport → Application → Link → Internet

<details>
<summary>Show answer</summary>

**C.** Application → Transport → Internet → Link

HTTP (application) over TCP (transport) over IP (internet) over Ethernet/Wi-Fi (link).

<sub>Section: Networks &amp; Protocols · id n2 · Booklet section: 2.3</sub>

</details>

### 95. What is the Policy Monitor in EDC for?

- **A.** Showing administrators a dashboard of all policy definitions and the assets they are attached to
- **B.** Re-checking policies during long-running (non-finite) transfers and stopping them when the policy is no longer satisfied
- **C.** Translating ODRL policies into access rules for the firewall in front of the provider's data plane
- **D.** Checking once, when the catalog is generated, which offers a requesting participant is allowed to see in that provider's catalog

<details>
<summary>Show answer</summary>

**B.** Re-checking policies during long-running (non-finite) transfers and stopping them when the policy is no longer satisfied

Example: a stream runs for months; when the agreement expires or the partner status is lost, the transfer is terminated. In our simulation the data plane re-checked the transfer state on every access.

<sub>Section: Data Spaces, DSP &amp; EDC · id ds25 · Booklet section: 3.8.5</sub>

</details>

### 96. Which statement about the 'AI Spaces' paper is correct?

- **A.** It is a single-author doctoral thesis submitted at the Technical University of Dortmund
- **B.** It is a technical specification published by the Eclipse Dataspace Working Group
- **C.** It is a joint whitepaper by Fraunhofer ISST, Fujitsu and the University of Tokyo
- **D.** It is the user manual of a commercial product sold jointly by Fujitsu and Fraunhofer

<details>
<summary>Show answer</summary>

**C.** It is a joint whitepaper by Fraunhofer ISST, Fujitsu and the University of Tokyo

Authors: three from Fraunhofer ISST, two from Fujitsu, one from the University of Tokyo. It is a concept/research whitepaper.

<sub>Section: The Role &amp; Research · id c9 · Booklet section: 5 (introduction)</sub>

</details>

### 97. Which three protocols make up the Dataspace Protocol?

- **A.** Discovery Protocol, Authentication Protocol and Streaming Protocol
- **B.** Catalog Protocol, Contract Negotiation Protocol, Transfer Process Protocol
- **C.** Registration Protocol, Clearing Protocol and Billing Protocol
- **D.** Identity Protocol, Policy Protocol and Data Plane Signaling Protocol

<details>
<summary>Show answer</summary>

**B.** Catalog Protocol, Contract Negotiation Protocol, Transfer Process Protocol

Plus a version metadata endpoint at /.well-known/dspace-version.

<sub>Section: Data Spaces, DSP &amp; EDC · id ds4 · Booklet section: 3.5</sub>

</details>

### 98. When must permission filtering happen in RAG?

- **A.** It is not needed if the system prompt says 'keep secrets'
- **B.** After the answer is generated, by deleting sentences
- **C.** Before retrieved chunks are placed into the model's context
- **D.** Only when the user complains

<details>
<summary>Show answer</summary>

**C.** Before retrieved chunks are placed into the model's context

In our run the buyer role never received the quality report, and the model answered 'I don't know'. Whatever is in the context can leak.

<sub>Section: LLMs, Agents, MCP &amp; RAG · id a21 · Booklet section: 4.6</sub>

</details>

### 99. What is encapsulation?

- **A.** Each layer compresses the data of the layer above before passing it down
- **B.** Each layer splits the data of the layer above into pieces of equal size
- **C.** Each layer adds its own header in front of the data from the layer above
- **D.** Each layer encrypts the data of the layer above with its own session key

<details>
<summary>Show answer</summary>

**C.** Each layer adds its own header in front of the data from the layer above

HTTP → TLS record → TCP segment → IP packet → Ethernet frame. The receiver removes them in reverse (decapsulation).

<sub>Section: Networks &amp; Protocols · id n11 · Booklet section: 2.3</sub>

</details>

### 100. What does the Secure Inter-Agent Gateway do?

- **A.** It mediates all interactions between agents of different organizations: raw data never leaves, only abstracted knowledge is exchanged, with guardrails
- **B.** It stores the raw data of all partners in one central place so that the agents can read it directly, without having to negotiate with each other
- **C.** It encrypts the connection between two agents with TLS, which the paper considers sufficient to prevent any leakage of confidential business information
- **D.** It translates the agents' messages between English and Japanese so that agents of companies in both countries can cooperate

<details>
<summary>Show answer</summary>

**A.** It mediates all interactions between agents of different organizations: raw data never leaves, only abstracted knowledge is exchanged, with guardrails

The guardrails are meant to prevent unintended disclosure and manipulation by malicious agents.

<sub>Section: Federated AI &amp; AI Spaces · id f14 · Booklet section: 5.4</sub>

</details>

### 101. In our RAG run the model said the source 'cuts off after "Batch 4471 was"'. What caused this?

- **A.** Context window: the prompt was too long, so the model could not read its last part
- **B.** Permission filter: the second half of the sentence was removed for the engineer role
- **C.** Chunking: the fact was split at a chunk boundary and only the first chunk was retrieved
- **D.** Hallucination: the model invented the missing words although the full text was provided

<details>
<summary>Show answer</summary>

**C.** Chunking: the fact was split at a chunk boundary and only the first chunk was retrieved

Chunk size, overlap and k interact: the chunk with the complete sentence ranked third (0.237) and k was 2.

<sub>Section: LLMs, Agents, MCP &amp; RAG · id a20 · Booklet section: 4.6</sub>

</details>

### 102. What does TLS NOT prove?

- **A.** That the server controls the private key belonging to the certificate it presented
- **B.** That third parties on the network cannot read the content of the exchange
- **C.** What role the peer has in a data space and what it is allowed to do with the data
- **D.** That the data has not been modified on its way between client and server

<details>
<summary>Show answer</summary>

**C.** What role the peer has in a data space and what it is allowed to do with the data

TLS proves control of the private key for a domain's certificate (OV and EV certificates also carry a validated organization name). Role and usage rights need e.g. DCP/Verifiable Credentials and ODRL policies.

<sub>Section: Networks &amp; Protocols · id n10 · Booklet section: 2.6.2</sub>

</details>

### 103. What must a TransferRequestMessage reference?

- **A.** The consumerPid of the negotiation in which the offer was first requested
- **B.** The offer id from the catalog, so that a negotiation is started implicitly
- **C.** The DID of the credential issuer that confirmed the consumer's membership
- **D.** The agreementId of an existing agreement between this consumer and provider

<details>
<summary>Show answer</summary>

**D.** The agreementId of an existing agreement between this consumer and provider

No agreement, no transfer. In our test, company D reusing B's agreement id got 400.

<sub>Section: Data Spaces, DSP &amp; EDC · id ds11 · Booklet section: 3.5.3</sub>

</details>

### 104. What is the order of the TCP three-way handshake?

- **A.** SYN-ACK → SYN → ACK
- **B.** ACK → SYN → FIN
- **C.** FIN → ACK → SYN
- **D.** SYN → SYN-ACK → ACK

<details>
<summary>Show answer</summary>

**D.** SYN → SYN-ACK → ACK

Our capture: [S], [S.], [.] — then data with [P.].

<sub>Section: Networks &amp; Protocols · id n6 · Booklet section: 2.4</sub>

</details>

### 105. What is serialization?

- **A.** Splitting a large message into several TCP segments that are reassembled by the receiver
- **B.** Encrypting data with a session key so that it can be sent safely over a public network
- **C.** Assigning a consecutive number to every row so that records can be processed in order
- **D.** Converting in-memory data into a byte/text format such as JSON for storage or transmission

<details>
<summary>Show answer</summary>

**D.** Converting in-memory data into a byte/text format such as JSON for storage or transmission

json.dumps() serializes; json.loads() deserializes. In FastAPI, Pydantic does it automatically.

<sub>Section: Data, Information &amp; Models · id d10 · Booklet section: 1.7</sub>

</details>

### 106. How does ISO/IEC 2382 define 'data'?

- **A.** Knowledge that has been validated by experts and can therefore be used directly as a basis for business decisions
- **B.** Facts that have been processed and placed in context so that they answer who, what, where and when for a human reader of a report
- **C.** A reinterpretable representation of information in a formalized manner suitable for communication, interpretation, or processing
- **D.** Any collection of records that is stored in a database management system and can be queried with a formal language

<details>
<summary>Show answer</summary>

**C.** A reinterpretable representation of information in a formalized manner suitable for communication, interpretation, or processing

That is the standard vocabulary definition. 'Processed facts with context' describes information, not data.

<sub>Section: Data, Information &amp; Models · id d1 · Booklet section: 1.1</sub>

</details>

### 107. What is an embedding?

- **A.** A compressed copy of a text that can be decompressed again without any loss of information
- **B.** A vector of numbers representing a text so that semantically similar texts lie close together
- **C.** A hyperlink stored in a document that points to the source from which the text was taken
- **D.** The identifier under which a chunk is stored in the vector store's primary key index

<details>
<summary>Show answer</summary>

**B.** A vector of numbers representing a text so that semantically similar texts lie close together

Similarity is usually measured with cosine similarity. Our demo used TF-IDF vectors as a simple stand-in for neural embeddings.

<sub>Section: LLMs, Agents, MCP &amp; RAG · id a19 · Booklet section: 4.6</sub>

</details>

### 108. Which JSON-RPC methods did we send to our MCP server to discover and use a tool?

- **A.** catalog/request and transfers/request
- **B.** tools/list and tools/call
- **C.** SELECT and INSERT
- **D.** GET /tools and POST /run

<details>
<summary>Show answer</summary>

**B.** tools/list and tools/call

tools/list returned name, description and inputSchema; tools/call returned content blocks with the result.

<sub>Section: LLMs, Agents, MCP &amp; RAG · id a15 · Booklet section: 4.5</sub>

</details>

### 109. Which pairing of test level and example is correct?

- **A.** Contract test: the response time of the data plane is measured under heavy load
- **B.** Integration test: two connectors are started and the negotiation must reach FINALIZED
- **C.** Unit test: the complete agent answers twenty questions of real planners in production
- **D.** End-to-end test: one function that compares two strings is called with fixed inputs

<details>
<summary>Show answer</summary>

**B.** Integration test: two connectors are started and the negotiation must reach FINALIZED

Unit: one function in isolation. Contract: conformance to an interface or specification. End-to-end: the whole path as a user sees it.

<sub>Section: Engineering, Research &amp; the Case · id g5 · Booklet section: 6.2, 7.2 step 6</sub>

</details>

### 110. Which HTTP method is 'safe' (does not change server state)?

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

### 111. Which pair are both constraints that implement relations and identity in a relational data model?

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

### 112. What is the purpose of the AI Bill of Materials (AI BOM) in 'AI Spaces'?

- **A.** To replace usage policies and contracts between the participants
- **B.** To calculate the licence costs of all models and datasets in a system before deployment
- **C.** To ensure transparency, traceability and auditability of composite AI systems
- **D.** To list the hardware components required for training large AI models

<details>
<summary>Show answer</summary>

**C.** To ensure transparency, traceability and auditability of composite AI systems

It is the centre of the third condition, quality management.

<sub>Section: The Role &amp; Research · id c13 · Booklet section: 5.5.3</sub>

</details>

### 113. Permissive vs. copyleft licences, and which does EDC use?

- **A.** Permissive licences apply to the documentation of a project only; copyleft licences apply to its source code and to its binaries
- **B.** Permissive licences such as Apache-2.0 (used by EDC) allow use in closed products; copyleft licences such as GPL require derived work to keep the licence
- **C.** Permissive licences such as GPL forbid any commercial use; copyleft licences such as Apache-2.0 (used by EDC) allow commercial use without any conditions at all
- **D.** Permissive licences expire ten years after the first release; copyleft licences remain valid for an unlimited period of time

<details>
<summary>Show answer</summary>

**B.** Permissive licences such as Apache-2.0 (used by EDC) allow use in closed products; copyleft licences such as GPL require derived work to keep the licence

At the Eclipse Foundation contributors accept the Eclipse Contributor Agreement and committers are elected.

<sub>Section: Engineering, Research &amp; the Case · id g11 · Booklet section: 6.6</sub>

</details>

### 114. In which order does the receiving side process an HTTPS request?

- **A.** Ethernet frame → IP packet → TCP segments reassembled → TLS decrypted → HTTP parsed → application
- **B.** HTTP parsed → TLS decrypted → TCP segments reassembled → IP packet → Ethernet frame → application
- **C.** IP packet → Ethernet frame → TLS decrypted → TCP segments reassembled → application → HTTP parsed
- **D.** TLS decrypted → Ethernet frame → IP packet → HTTP parsed → TCP segments reassembled → application

<details>
<summary>Show answer</summary>

**A.** Ethernet frame → IP packet → TCP segments reassembled → TLS decrypted → HTTP parsed → application

Decapsulation is encapsulation in reverse.

<sub>Section: Networks &amp; Protocols · id n20 · Booklet section: 2.3, 2.7</sub>

</details>

### 115. Which two techniques protect model updates in federated learning?

- **A.** JSON-LD contexts (updates become self-describing) and DCAT catalogs (updates become discoverable by the other participants)
- **B.** Larger batch sizes (fewer updates are sent in total) and a higher learning rate (training finishes earlier)
- **C.** Secure aggregation (the coordinator only sees the sum of updates) and differential privacy (calibrated noise is added)
- **D.** Idempotent HTTP methods (updates can be resent safely) and a circuit breaker (failing clients are skipped)

<details>
<summary>Show answer</summary>

**C.** Secure aggregation (the coordinator only sees the sum of updates) and differential privacy (calibrated noise is added)

Both reduce what can be inferred about a single participant's data.

<sub>Section: Federated AI &amp; AI Spaces · id f6 · Booklet section: 5.2</sub>

</details>

### 116. TCP vs. UDP?

- **A.** TCP is connection-oriented with ordered, reliable delivery and retransmission; UDP is connectionless without these guarantees
- **B.** UDP is connection-oriented with ordered, reliable delivery; TCP is connectionless and may lose or reorder data on the way to the receiver
- **C.** TCP is used inside local networks only; UDP is the protocol for traffic that crosses the public internet
- **D.** TCP encrypts all data by default; UDP sends everything in plain text and therefore needs TLS on top

<details>
<summary>Show answer</summary>

**A.** TCP is connection-oriented with ordered, reliable delivery and retransmission; UDP is connectionless without these guarantees

TCP: HTTP/1.1, HTTP/2, databases. UDP: DNS, live media, QUIC (HTTP/3).

<sub>Section: Networks &amp; Protocols · id n5 · Booklet section: 2.4</sub>

</details>

### 117. What is a policy scope in EDC?

- **A.** The context in which a policy is evaluated, e.g. catalog, contract.negotiation or transfer.process; functions are registered per scope
- **B.** The set of assets a policy is attached to; it is defined by the assetsSelector of the contract definition
- **C.** The time period during which a policy is valid; after it ends, agreements based on the policy are retired
- **D.** The list of participants to whom a policy definition is visible in the catalog; it is set per contract definition by the provider's administrator

<details>
<summary>Show answer</summary>

**A.** The context in which a policy is evaluated, e.g. catalog, contract.negotiation or transfer.process; functions are registered per scope

The same policy can be evaluated at several points with different available information.

<sub>Section: EDC in Practice · id e13 · Booklet section: 3.8.4</sub>

</details>

### 118. Which responses did the real EDC data plane give?

- **A.** 200 with the EDR token, 401 without a token, 403 with a wrong token
- **B.** 201 with the EDR token, 403 without a token, 401 with a wrong token
- **C.** 200 with the EDR token, 404 without a token, 500 with a wrong token
- **D.** 200 in all three cases, because the agreement is checked elsewhere

<details>
<summary>Show answer</summary>

**A.** 200 with the EDR token, 401 without a token, 403 with a wrong token

Authentication missing → 401; token present but not valid for this transfer → 403.

<sub>Section: EDC in Practice · id e10 · Booklet section: 3.8.6, 2.8</sub>

</details>

### 119. What does 'stateless' mean in REST?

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

### 120. What is REST?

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

### 121. Why can an LLM not answer questions about a company's internal documents by itself?

- **A.** Because internal documents are usually written in formats such as PDF, which language models cannot read at all
- **B.** Its knowledge comes from training data up to a cutoff; private or newer data must be supplied through the context (retrieval) or tools
- **C.** It can, because all documents that exist are part of its training data; it only needs the right prompt to recall them word for word from memory
- **D.** Because the model forgets its training data after each request and must be retrained before every new question

<details>
<summary>Show answer</summary>

**B.** Its knowledge comes from training data up to a cutoff; private or newer data must be supplied through the context (retrieval) or tools

This is the motivation for RAG and tool calling.

<sub>Section: LLMs, Agents, MCP &amp; RAG · id a3 · Booklet section: 4.2</sub>

</details>

### 122. What does the coordinator do in the aggregation step of federated averaging (FedAvg)?

- **A.** It sums the clients' gradients without any weighting and sends each client a different model back
- **B.** It concatenates the clients' training data and retrains the model from scratch on the combined set
- **C.** It averages the clients' model weights, weighted by each client's number of training samples
- **D.** It keeps the weights of the client with the lowest local error and discards the weights of all the others

<details>
<summary>Show answer</summary>

**C.** It averages the clients' model weights, weighted by each client's number of training samples

In code: w_global = sum(n_k / n \* w_k). Then the next round starts from w_global.

<sub>Section: Federated AI &amp; AI Spaces · id f2 · Booklet section: 5.2</sub>

</details>

### 123. How does ISO/IEC/IEEE 42010 define the architecture of a system?

- **A.** The complete source code of a system, together with its build scripts and the configuration files of all deployment environments
- **B.** The graphical user interface of a system and the style guide that defines its colours, its fonts and the layout of its pages
- **C.** The fundamental concepts or properties of a system in its environment, embodied in its elements, their relationships and design principles
- **D.** The list of all servers, network devices and cables on which a system runs in the data centre of the organization that operates it

<details>
<summary>Show answer</summary>

**C.** The fundamental concepts or properties of a system in its environment, embodied in its elements, their relationships and design principles

Architecture answers: which elements, which interfaces between them, and why it was decided this way.

<sub>Section: Engineering, Research &amp; the Case · id g1 · Booklet section: 6.1</sub>

</details>

### 124. What is a data model compared to an information model?

- **A.** A more abstract description of the same concepts that leaves out attributes and relationships between the objects
- **B.** A copy of the information model in another natural language, e.g. German instead of English
- **C.** The implementation of the concepts for a specific technology, e.g. tables, columns and types in PostgreSQL
- **D.** The documentation of the business processes in which the information is created and used

<details>
<summary>Show answer</summary>

**C.** The implementation of the concepts for a specific technology, e.g. tables, columns and types in PostgreSQL

Same concepts, concrete technology: tables, columns, types, keys, constraints.

<sub>Section: Data, Information &amp; Models · id d5 · Booklet section: 1.5, 1.4</sub>

</details>

### 125. In EDC, what does a contract definition do?

- **A.** It lists the consumers that are allowed to connect, together with their API keys
- **B.** It links a set of assets (assetsSelector) to an access policy and a contract policy
- **C.** It stores the signed agreement between provider and consumer after a negotiation
- **D.** It defines the data types and required fields of the assets that a provider offers

<details>
<summary>Show answer</summary>

**B.** It links a set of assets (assetsSelector) to an access policy and a contract policy

Assets, policy definitions and contract definitions are the three things a provider configures; offers in the catalog are generated from them.

<sub>Section: Data Spaces, DSP &amp; EDC · id ds15 · Booklet section: 3.8.3</sub>

</details>

### 126. How does the focus of interoperability shift with AI Spaces, according to the paper?

- **A.** From open standards to proprietary formats, because agents of different vendors need vendor-specific message types in order to cooperate at all
- **B.** From exchange between companies back to data silos, because agents work best with the data of one organization
- **C.** From semantic to purely technical interoperability, because language models make shared vocabularies and ontologies unnecessary
- **D.** From the data layer (agreed data formats) to the interaction layer: how AI systems request information, delegate tasks and negotiate access

<details>
<summary>Show answer</summary>

**D.** From the data layer (agreed data formats) to the interaction layer: how AI systems request information, delegate tasks and negotiate access

Data standards remain necessary; a new dimension is added on top of them.

<sub>Section: Federated AI &amp; AI Spaces · id f19 · Booklet section: 5.5.2, 1.8</sub>

</details>

### 127. Where should validation happen in a well-designed service?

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

### 128. Why use NUMERIC(12,2) instead of FLOAT for money?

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

### 129. What do the three roles Issuer, Holder and Verifier mean for verifiable credentials?

- **A.** Issuer, holder and verifier are three replicas of one central identity provider that must agree before a login is accepted
- **B.** Issuer is the data consumer; the holder is the data provider; the verifier is the data plane that checks tokens on every request that it receives
- **C.** Issuer stores the data; the holder transfers it to the verifier; the verifier confirms receipt and deletes its copy afterwards
- **D.** Issuer signs a credential about the holder; the holder stores and presents it; the verifier checks signature and decides whether to accept it

<details>
<summary>Show answer</summary>

**D.** Issuer signs a credential about the holder; the holder stores and presents it; the verifier checks signature and decides whether to accept it

DCP is based on this model. The verifier decides which issuers (trust anchors) it trusts.

<sub>Section: Data Spaces, DSP &amp; EDC · id ds18 · Booklet section: 3.6.2</sub>

</details>

### 130. You insert a manual value into a column defined GENERATED ALWAYS AS IDENTITY. What happens?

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

### 131. Which document standardizes HTTP semantics (methods, status codes)?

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

### 132. Why prefer TIMESTAMPTZ for data exchanged between organizations?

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

### 133. What is continuous integration (CI)?

- **A.** Every developer works on a private copy for months and merges once, shortly before the deadline
- **B.** Every server is configured by hand, and the steps are written down in a wiki page afterwards
- **C.** Every change is built and tested automatically as soon as it is pushed to the shared repository
- **D.** Every release is installed manually by an operator after a weekly meeting of all the teams

<details>
<summary>Show answer</summary>

**C.** Every change is built and tested automatically as soon as it is pushed to the shared repository

Continuous delivery then keeps every tested version ready to release; continuous deployment also releases it automatically.

<sub>Section: Engineering, Research &amp; the Case · id g9 · Booklet section: 6.5</sub>

</details>

### 134. What is an API?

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

### 135. What does the request header 'Accept: application/json' express?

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

### 136. What is the main weakness of TF-IDF vectors compared with neural embeddings for retrieval?

- **A.** They only work for English texts and fail for German technical documents
- **B.** They need a GPU for every query, which makes retrieval slow and expensive
- **C.** They cannot be compared with cosine similarity, so ranking needs another metric
- **D.** They match shared words, not meaning, so paraphrases and synonyms are missed

<details>
<summary>Show answer</summary>

**D.** They match shared words, not meaning, so paraphrases and synonyms are missed

The pipeline is identical; only the vectorizer changes. Neural embeddings place texts with similar meaning close together.

<sub>Section: LLMs, Agents, MCP &amp; RAG · id a32 · Booklet section: 4.6</sub>

</details>

### 137. What is the typical MTU of Ethernet?

- **A.** 1500 bytes
- **B.** 64 bytes
- **C.** 1 megabyte
- **D.** 65,535 bytes

<details>
<summary>Show answer</summary>

**A.** 1500 bytes

Larger messages are split by TCP into multiple segments.

<sub>Section: Networks &amp; Protocols · id n15 · Booklet section: 2.3</sub>

</details>

### 138. What did our FedAvg run with three organizations show?

- **A.** Organization A alone reached the lowest error of all, because it had the largest number of training samples
- **B.** The pooled model failed to converge, while the federated model reached zero error right after the first round
- **C.** The federated model stayed worse than every local model in all 30 rounds, because averaging weights destroys what each client has learned
- **D.** After 30 rounds the federated model reached the same test error as the pooled model (0.089); A and B alone had 7.5 and 3.5

<details>
<summary>Show answer</summary>

**D.** After 30 rounds the federated model reached the same test error as the pooled model (0.089); A and B alone had 7.5 and 3.5

In A's data x2 is almost constant and in B's data x1, so neither could learn the full relation alone. No rows were moved.

<sub>Section: Federated AI &amp; AI Spaces · id f3 · Booklet section: 5.2</sub>

</details>

### 139. Which software and specifications belong to the Eclipse Dataspace Working Group, which Fraunhofer ISST's expertise page names?

- **A.** Eclipse Dataspace Components (EDC), the Dataspace Protocol and the Decentralized Claims Protocol
- **B.** Apache Kafka, Apache Flink and the Confluent Schema Registry for streaming between companies and suppliers
- **C.** Keycloak, Open Policy Agent and HashiCorp Vault as a central identity and policy platform
- **D.** Hyperledger Fabric, Ethereum smart contracts and the InterPlanetary File System for storage

<details>
<summary>Show answer</summary>

**A.** Eclipse Dataspace Components (EDC), the Dataspace Protocol and the Decentralized Claims Protocol

The working group hosts EDC (software) and the specifications DSP and DCP. According to the Eclipse project pages, a Fraunhofer ISST researcher is a committer in EDC and DCP.

<sub>Section: The Role &amp; Research · id c11 · Booklet section: 3.3, 6.6</sub>

</details>

### 140. The asset in the sample has a dataAddress with a baseUrl. What is it, and who sees it?

- **A.** The location of the actual data in the provider's backend; it is used by the provider's data plane and is not published in the catalog
- **B.** The consumer's callback address; the provider's control plane sends agreement and start messages to it
- **C.** The public address of the provider's DSP endpoint; consumers read it from the catalog to start a negotiation for the offered asset there
- **D.** The address of the consumer's storage; the provider's data plane pushes the data there after the agreement

<details>
<summary>Show answer</summary>

**A.** The location of the actual data in the provider's backend; it is used by the provider's data plane and is not published in the catalog

The catalog showed only public properties (name, contenttype), the offer and the distributions.

<sub>Section: EDC in Practice · id e2 · Booklet section: 3.8.3, 3.8.6</sub>

</details>

### 141. In our real run, the agent asked for the price list for 'price-benchmarking'. What happened?

- **A.** The tool returned 'human approval required' because the agent's mandate does not cover that purpose; the agent reported this instead of misstating the purpose
- **B.** The tool delivered the price list because membership was sufficient; the agent then warned that the data must not be used for planning
- **C.** The provider terminated the negotiation because the agent's credentials did not include the region EU; the agent retried with another purpose in a second tool call
- **D.** The agent refused to call the tool at all because its system prompt forbids price requests; no request reached the MCP server

<details>
<summary>Show answer</summary>

**A.** The tool returned 'human approval required' because the agent's mandate does not cover that purpose; the agent reported this instead of misstating the purpose

The stock request (purpose production-planning) succeeded with an agreement id as provenance. This shows a guardrail in code plus human-in-the-loop.

<sub>Section: LLMs, Agents, MCP &amp; RAG · id a11 · Booklet section: 4.7</sub>

</details>

### 142. In the booklet's case, why does the agent use an MCP server instead of calling the Management API directly?

- **A.** The Management API cannot start contract negotiations, so a second protocol is needed for every contract request of the agent
- **B.** The Management API is very broad; the MCP server exposes only two permitted actions and is the place for the mandate check and the audit log
- **C.** The Management API is much slower than MCP, because it uses HTTP while MCP always uses a faster binary transport protocol underneath
- **D.** The Management API is public on the internet by design, so agents are not allowed to call it for legal and contractual reasons

<details>
<summary>Show answer</summary>

**B.** The Management API is very broad; the MCP server exposes only two permitted actions and is the place for the mandate check and the audit log

A narrow, purpose-built tool surface is easier to secure and to audit than a general administration interface.

<sub>Section: Engineering, Research &amp; the Case · id g15 · Booklet section: 7.2 step 4, 4.7</sub>

</details>

### 143. What does a large language model do at its core?

- **A.** Given a text, it translates it into logical rules and derives the answer by formal reasoning
- **B.** Given a question, it retrieves the best matching answer from a database of stored facts
- **C.** Given a sequence of tokens, it predicts the next token; text is generated by repeating this
- **D.** Given a prompt, it searches the web and summarizes the pages that it finds most relevant

<details>
<summary>Show answer</summary>

**C.** Given a sequence of tokens, it predicts the next token; text is generated by repeating this

Everything else (tools, retrieval, memory) is built around the model by the application.

<sub>Section: LLMs, Agents, MCP &amp; RAG · id a1 · Booklet section: 4.2</sub>

</details>

### 144. What does a PRIMARY KEY guarantee?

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

### 145. Which statement about the design options for an agent's mandate is correct?

- **A.** As local configuration it is simple but invisible to the provider; as a credential it could be verified with DCP, but its format is not standardized
- **B.** A mandate is unnecessary, because the system prompt already tells the language model which contracts it is allowed to accept
- **C.** As local configuration it is verified by the provider on every single request; as a credential it would remain hidden from all of the other parties involved
- **D.** A mandate has to be stored in the provider's database, because only the provider may limit what a consumer's agent does

<details>
<summary>Show answer</summary>

**A.** As local configuration it is simple but invisible to the provider; as a credential it could be verified with DCP, but its format is not standardized

A third option: a declared purpose in the request that the provider checks with a policy function; the purpose itself cannot be proven.

<sub>Section: Engineering, Research &amp; the Case · id g17 · Booklet section: 7.2 step 3</sub>

</details>

### 146. The catalog entry listed two distributions: HttpData-PULL and HttpData-PUSH. What does a distribution express?

- **A.** A geographic region in which a copy of the dataset is stored, and the legal jurisdiction that applies to it
- **B.** A version of the dataset with its release date, and the checksum that a consumer uses to verify the download
- **C.** A way the dataset can be obtained (transfer type/format) and the DataService endpoint where negotiation and transfer are started
- **D.** A group of consumers to which the dataset has already been delivered, and the agreements under which this happened in the past months

<details>
<summary>Show answer</summary>

**C.** A way the dataset can be obtained (transfer type/format) and the DataService endpoint where negotiation and transfer are started

The consumer picks one of the offered formats in its transfer request (transferType).

<sub>Section: EDC in Practice · id e17 · Booklet section: 3.5.1, 3.8.6</sub>

</details>

### 147. Provider and consumer disagree about the state of a negotiation. What does the specification require?

- **A.** The provider's state is authoritative and the consumer must adopt it
- **B.** Both sides retry the last message until their states match again
- **C.** The dataspace authority decides which of the two states is valid
- **D.** The negotiation must be terminated; a new one may be started

<details>
<summary>Show answer</summary>

**D.** The negotiation must be terminated; a new one may be started

Both parties must have the same state. FINALIZED and TERMINATED are terminal states; a new attempt needs a new negotiation.

<sub>Section: Data Spaces, DSP &amp; EDC · id ds8 · Booklet section: 3.5.2</sub>

</details>

### 148. What is federated learning?

- **A.** Copying the data of several parties into one central data lake and training a single model there under a joint contract
- **B.** Training a shared model on the data of several parties while the raw data stays where it is; only model updates are exchanged
- **C.** Training a separate model per organization and letting the users choose, at query time, which organization's model should answer them
- **D.** Retrieving passages from several organizations at question time and passing them to a language model as its context

<details>
<summary>Show answer</summary>

**B.** Training a shared model on the data of several parties while the raw data stays where it is; only model updates are exchanged

McMahan et al. (2017). It is pattern 1 of AI Spaces: collaborative model development.

<sub>Section: Federated AI &amp; AI Spaces · id f1 · Booklet section: 5.2, 5.1</sub>

</details>

### 149. What does 'AI Spaces' section 6.1 propose, and how did our demo mirror it?

- **A.** Agents that bypass contract negotiation for speed: our demo let the model call the supplier's backend directly with a stored API key
- **B.** Next-generation connectors that let agents access data spaces at reasoning time, e.g. via MCP: our MCP server wrapped a connector's catalog, negotiation and transfer
- **C.** A central vector database that replaces connectors: our demo copied the supplier's data into the consumer's index before the agent started working on the user's request
- **D.** Fine-tuning one shared model on all participants' data: our demo trained the model on the supplier's stock levels and prices

<details>
<summary>Show answer</summary>

**B.** Next-generation connectors that let agents access data spaces at reasoning time, e.g. via MCP: our MCP server wrapped a connector's catalog, negotiation and transfer

The agent saw only two tools; the connector address, the negotiation, the data-plane token, the mandate check and the audit log stayed in the code behind the MCP server.

<sub>Section: LLMs, Agents, MCP &amp; RAG · id a16 · Booklet section: 5.6, 4.7</sub>

</details>

### 150. What is free-riding in federated learning, according to the AI Spaces paper?

- **A.** A participant leaves before the last round; the paper says the model must then be deleted by all other participants
- **B.** A participant trains on public data only; the paper regards this as the preferred way to protect data sovereignty
- **C.** A participant sends more updates than allowed per round; the paper proposes to bill every additional update to that participant separately
- **D.** A participant benefits from the shared model without really contributing; the paper cites detection through model weight analysis

<details>
<summary>Show answer</summary>

**D.** A participant benefits from the shared model without really contributing; the paper cites detection through model weight analysis

The paper uses it to show that contributions can be assessed technically, a prerequisite for credible incentive design.

<sub>Section: Federated AI &amp; AI Spaces · id f8 · Booklet section: 5.2, 5.5.1</sub>

</details>

### 151. Our request_data tool returned 'provenance' next to the data. What was in it, and why does it matter?

- **A.** The names of the employees who approved the contract, so that responsibility is documented for audits
- **B.** The provider's id, the agreement id and the allowed purpose, so every answer of the agent can be traced to a source and its usage conditions
- **C.** The full ID token and the EDR token, so the agent can call the provider's data plane again without the connector in all of its later tool calls
- **D.** The model's reasoning steps and token usage, so the cost of every answer can be charged to the right department

<details>
<summary>Show answer</summary>

**B.** The provider's id, the agreement id and the allowed purpose, so every answer of the agent can be traced to a source and its usage conditions

Traceability is one of the quality goals in 'AI Spaces' (transparency, traceability, auditability).

<sub>Section: LLMs, Agents, MCP &amp; RAG · id a29 · Booklet section: 4.7, 5.5.3</sub>

</details>

### 152. What does 'top-k retrieval with cosine similarity' mean?

- **A.** Train a classifier on k labelled chunks and use it to decide for every chunk whether it is relevant to the question
- **B.** Split the question into k keywords and return every chunk that contains all of these keywords at least once
- **C.** Compute the angle-based similarity between the question vector and every chunk vector and keep the k most similar chunks
- **D.** Sort all chunks by their length and return the k chunks whose length is closest to the length of the question

<details>
<summary>Show answer</summary>

**C.** Compute the angle-based similarity between the question vector and every chunk vector and keep the k most similar chunks

In our run k was 2 and the best chunk scored 0.494.

<sub>Section: LLMs, Agents, MCP &amp; RAG · id a33 · Booklet section: 4.6</sub>

</details>

### 153. In the provider-push run, what did the consumer put into the transfer request, and how did the transfer end?

- **A.** Nothing; the provider chose the destination from the consumer's DID document and the transfer was SUSPENDED
- **B.** A dataDestination (the consumer's endpoint to push to); the transfer reached COMPLETED after the data was sent
- **C.** An EDR token for the provider's public endpoint; the transfer stayed in STARTED until it was terminated
- **D.** The consumer's database credentials; the provider wrote the rows directly into the consumer's tables

<details>
<summary>Show answer</summary>

**B.** A dataDestination (the consumer's endpoint to push to); the transfer reached COMPLETED after the data was sent

A pushed finite dataset completes; a pull transfer to an API stays STARTED until someone ends it.

<sub>Section: EDC in Practice · id e16 · Booklet section: 3.8.6, 3.5.3</sub>

</details>

### 154. Why are information models often based on standards such as UBL, HL7 FHIR or ISO 3166?

- **A.** Because using a standard removes the need to validate incoming data against a schema
- **B.** So that independent organizations share the same definitions and achieve semantic interoperability
- **C.** Because standards guarantee that data is encrypted while it is exchanged between partners
- **D.** So that every organization is forced to use the same database product and table structure for all their data

<details>
<summary>Show answer</summary>

**B.** So that independent organizations share the same definitions and achieve semantic interoperability

Shared definitions (what is a 'customer', 'order', 'patient', 'country code') are the basis of interoperability.

<sub>Section: Data, Information &amp; Models · id d8 · Booklet section: 1.4, 1.8</sub>

</details>

### 155. What is the Model Context Protocol (MCP)?

- **A.** An open protocol, based on JSON-RPC 2.0, that standardizes how AI applications connect to external tools and data sources
- **B.** A file format in which prompts, tool definitions and conversation history are stored so that they can be replayed later
- **C.** The successor of the Dataspace Protocol that adds contract negotiation between AI agents of different companies
- **D.** A protocol for exchanging model weights between organizations during federated training, based on gRPC and protocol buffers

<details>
<summary>Show answer</summary>

**A.** An open protocol, based on JSON-RPC 2.0, that standardizes how AI applications connect to external tools and data sources

It connects a model application to tools. It does not define contracts, policies or organizational identity.

<sub>Section: LLMs, Agents, MCP &amp; RAG · id a12 · Booklet section: 4.5</sub>

</details>

### 156. In the Claude Messages API, which stop_reason tells your loop that the model wants a tool to be executed, and which that it is finished?

- **A.** "pause_turn" means the model is done; "refusal" means a tool has to be executed first
- **B.** "tool_use" means execute the requested tools and continue; "end_turn" means the model is done
- **C.** "end_turn" means execute the requested tools and continue; "tool_use" means the model is done
- **D.** "max_tokens" means execute the requested tools; "stop_sequence" means the model is done

<details>
<summary>Show answer</summary>

**B.** "tool_use" means execute the requested tools and continue; "end_turn" means the model is done

The loop: call the model, if stop_reason is end_turn break, otherwise run the tool_use blocks and append tool_result blocks.

<sub>Section: LLMs, Agents, MCP &amp; RAG · id a25 · Booklet section: 4.3, 4.4</sub>

</details>

### 157. Which layers does the AI Spaces structure (Figure 5 of the paper) have?

- **A.** Control plane, data plane, identity hub and federated catalog, as in the component model of the Eclipse Dataspace Components
- **B.** Data, information, knowledge and wisdom, each of which is owned by a different organization of the ecosystem and exchanged by contract
- **C.** Foundation (data spaces), technology (three collaboration patterns), institutional (incentives, standardization, quality), application (use cases)
- **D.** Physical, data link, network, transport, session, presentation and application, as in the OSI reference model for computer networks

<details>
<summary>Show answer</summary>

**C.** Foundation (data spaces), technology (three collaboration patterns), institutional (incentives, standardization, quality), application (use cases)

Each inner layer is a prerequisite for the layer around it.

<sub>Section: Federated AI &amp; AI Spaces · id f18 · Booklet section: 5.1</sub>

</details>

### 158. A receiver gets only the value 42. What are the two ways to make its meaning clear?

- **A.** Convert the value to a string before sending, or send it in binary form together with its length in bytes
- **B.** Send the value twice over different connections, or add a checksum so the receiver can detect transmission errors afterwards
- **C.** Encrypt the value with the receiver's public key, or sign it with the sender's private key before sending
- **D.** Send the meaning along with the data (self-describing), or agree on the meaning beforehand (a shared information model)

<details>
<summary>Show answer</summary>

**D.** Send the meaning along with the data (self-describing), or agree on the meaning beforehand (a shared information model)

In practice both are combined: JSON keys are small labels, and the exact definitions live in an agreed information model.

<sub>Section: Data, Information &amp; Models · id d12 · Booklet section: 1.2</sub>

</details>

### 159. Who sends the ContractAgreementMessage?

- **A.** The provider
- **B.** The credential issuer
- **C.** Either side
- **D.** The consumer

<details>
<summary>Show answer</summary>

**A.** The provider

Only the provider issues the agreement (state AGREED). The consumer then verifies it (VERIFIED) and the provider finalizes (FINALIZED).

<sub>Section: Data Spaces, DSP &amp; EDC · id ds7 · Booklet section: 3.5.2</sub>

</details>

### 160. In JSON-RPC 2.0 (used by MCP), what distinguishes a notification from a request?

- **A.** A notification carries an error object instead of a result; otherwise it has the same fields as a request
- **B.** A notification is sent by the server and a request by the client; both carry an id and both get a response
- **C.** A notification is sent over a second connection; a request uses the main connection and blocks it
- **D.** A notification has no id and gets no response; a request has an id that the response repeats

<details>
<summary>Show answer</summary>

**D.** A notification has no id and gets no response; a request has an id that the response repeats

In our raw run, notifications/initialized had no id and no reply; initialize, tools/list and two tools/call requests had ids 1 to 4.

<sub>Section: LLMs, Agents, MCP &amp; RAG · id a27 · Booklet section: 4.5</sub>

</details>

### 161. Which three layers of information does a practical AI BOM integrate, according to the paper?

- **A.** The source code of the model, the compiled binaries, and the container images in which these binaries are shipped to the customers of the provider
- **B.** Component-level information (e.g. model cards), system- or service-level context, and operational evidence such as evaluation runs and approvals
- **C.** The hardware inventory (e.g. GPUs), the software licences (per seat), and the energy consumption of each individual training run
- **D.** The catalog entries, the contract agreements, and the transfer logs of the connector through which the training data was fetched

<details>
<summary>Show answer</summary>

**B.** Component-level information (e.g. model cards), system- or service-level context, and operational evidence such as evaluation runs and approvals

Drivers named in the paper: the EU AI Act, ISO/IEC 42001 and CycloneDX's ML BOM; integration with CI/CD and MLOps.

<sub>Section: Federated AI &amp; AI Spaces · id f20 · Booklet section: 5.5.3</sub>

</details>

### 162. Why can two companies get different catalogs from the same provider?

- **A.** Each company's connector filters the full catalog locally according to its own preferences and business rules
- **B.** The provider publishes one static catalog per programming language that consumers use
- **C.** The catalog is replicated between regions and some replicas are updated later than others
- **D.** The catalog is generated per request from the requester's verified credentials and the provider's policies

<details>
<summary>Show answer</summary>

**D.** The catalog is generated per request from the requester's verified credentials and the provider's policies

Our run: B (member, EU) saw 1 dataset; C (no credential) and D (member, US) saw 0.

<sub>Section: Data Spaces, DSP &amp; EDC · id ds17 · Booklet section: 3.5.1, 3.7</sub>

</details>

### 163. What is prompt injection?

- **A.** Sending many requests in a short time in order to exhaust the rate limit of the model provider
- **B.** Adding examples and detailed instructions to a prompt in order to improve the quality of the model's answers to a given question
- **C.** Inserting retrieved documents into the prompt so that the model can ground its answer in those sources
- **D.** Instructions hidden in untrusted content (a web page, a document, a tool result) that try to redirect the model's behaviour

<details>
<summary>Show answer</summary>

**D.** Instructions hidden in untrusted content (a web page, a document, a tool result) that try to redirect the model's behaviour

Therefore: treat tool results and retrieved text as data, and enforce permissions outside the model.

<sub>Section: LLMs, Agents, MCP &amp; RAG · id a9 · Booklet section: 4.4</sub>

</details>

### 164. EDC's documentation advises against modelling each of a million parts as its own asset. Why?

- **A.** Catalog requests would then return the data of all parts, which would reveal confidential stock levels
- **B.** Each asset needs at least one contract negotiation and transfer process; model one asset (e.g. an API) for the whole set instead
- **C.** Every asset must be described by its own information model, which would have to be standardized a million times
- **D.** The Management API accepts at most ten thousand assets per connector, so larger sets cannot be registered at all in one connector

<details>
<summary>Show answer</summary>

**B.** Each asset needs at least one contract negotiation and transfer process; model one asset (e.g. an API) for the whole set instead

Granularity is a design decision: model assets so that few negotiations and transfers are needed.

<sub>Section: Data Spaces, DSP &amp; EDC · id ds24 · Booklet section: 3.8.3</sub>

</details>

### 165. In DSP terminology, what is a 'Participant Agent'?

- **A.** The neutral organization that registers participants and operates the dataspace's governance
- **B.** An AI agent based on a large language model that negotiates contracts autonomously for a company without human review
- **C.** A technical system that acts in the dataspace on behalf of a participant, e.g. a connector or catalog service
- **D.** A human employee who is authorized to sign data-sharing contracts on behalf of the participant

<details>
<summary>Show answer</summary>

**C.** A technical system that acts in the dataspace on behalf of a participant, e.g. a connector or catalog service

The word 'agent' predates AI agents here. The interesting research question for this job: what changes when the system acting for a participant is an AI agent?

<sub>Section: Data Spaces, DSP &amp; EDC · id ds3 · Booklet section: 3.4</sub>

</details>

### 166. Access policy vs. contract policy in EDC?

- **A.** Access policy: applies to the consumer's side of a contract. Contract policy: applies to the provider's side; both are shown in the offer in the catalog for everyone
- **B.** Access policy: who may see/request the offer at all (not shown to the other party). Contract policy: the terms that appear in the offer and become the agreement
- **C.** Access policy: evaluated only during data transfer. Contract policy: evaluated only when the catalog is generated; neither becomes part of the agreement
- **D.** Access policy: written by the dataspace authority for all members. Contract policy: written by the consumer and sent to the provider with the request

<details>
<summary>Show answer</summary>

**B.** Access policy: who may see/request the offer at all (not shown to the other party). Contract policy: the terms that appear in the offer and become the agreement

In our scenario 'members-only' was the access policy and 'Region EU + purpose production-planning' the contract policy.

<sub>Section: Data Spaces, DSP &amp; EDC · id ds16 · Booklet section: 3.8.3, 3.7</sub>

</details>

### 167. 401 vs. 403?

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

### 168. What do the Federated Catalog and the Identity Hub do in EDC?

- **A.** Federated Catalog: crawls and caches other participants' catalogs. Identity Hub: stores and presents verifiable credentials (DCP)
- **B.** Federated Catalog: trains a shared model on all participants' catalogs. Identity Hub: issues credentials to members of the dataspace
- **C.** Federated Catalog: executes transfers between several providers. Identity Hub: resolves domain names of connectors
- **D.** Federated Catalog: stores the participants' datasets centrally. Identity Hub: stores their passwords and API keys

<details>
<summary>Show answer</summary>

**A.** Federated Catalog: crawls and caches other participants' catalogs. Identity Hub: stores and presents verifiable credentials (DCP)

Together with the control plane and data plane they are the key EDC components.

<sub>Section: Data Spaces, DSP &amp; EDC · id ds23 · Booklet section: 3.8.1</sub>

</details>

### 169. How should you honestly describe EDC experience gained from this preparation?

- **A.** Say exactly what you did yourself: 'I ran the official samples locally' only if you did; otherwise 'I studied the outputs and the client code of a sample run'
- **B.** 'I am familiar with all EDC extensions and contributed to them', because I read the sample configuration files
- **C.** 'I have operated EDC connectors in production for several industrial partners', because the samples behave like production systems in every respect
- **D.** 'I have no knowledge of EDC at all', because studying or running samples does not count as any kind of experience

<details>
<summary>Show answer</summary>

**A.** Say exactly what you did yourself: 'I ran the official samples locally' only if you did; otherwise 'I studied the outputs and the client code of a sample run'

Interviewers who build these components notice overstated claims immediately; precise, modest statements are credible.

<sub>Section: EDC in Practice · id e18 · Booklet section: 3.8.7</sub>

</details>

### 170. What does 'AI Spaces' say motivates organizations to keep participating (incentive design)?

- **A.** Not only financial reward but also non-monetary value: access to shared data, participation in governance, and reputation from visible contributions
- **B.** Only direct payment per dataset; the paper argues that non-monetary incentives do not work between competing companies in practice over a longer period of time
- **C.** Free computing resources: the operator of the AI Space provides GPUs to every organization that contributes its data
- **D.** A legal obligation: participants are required by European regulation to share their data and models with all other members

<details>
<summary>Show answer</summary>

**A.** Not only financial reward but also non-monetary value: access to shared data, participation in governance, and reputation from visible contributions

Incentive design is the first of the three institutional conditions.

<sub>Section: The Role &amp; Research · id c15 · Booklet section: 5.5.1</sub>

</details>

### 171. You POST a part whose ID already exists. Which status code fits best?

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

### 172. Why does idempotency matter in practice?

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

### 173. What is a FOREIGN KEY?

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

### 174. FastAPI returns 422 when quantity = "many". Why?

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

### 175. Where must authorization for an agent's actions be enforced?

- **A.** In the system prompt, by instructing the model clearly which actions it must never take
- **B.** In the tool/service code and policies outside the model, with least privilege and audit logging
- **C.** In the model itself, by fine-tuning it on examples of allowed and forbidden tool calls
- **D.** In the user interface, by hiding the buttons for actions the current user may not perform

<details>
<summary>Show answer</summary>

**B.** In the tool/service code and policies outside the model, with least privilege and audit logging

Our MCP server refused the price contract in code (agent mandate), regardless of what the model wanted. A prompt is guidance, not a security boundary.

<sub>Section: LLMs, Agents, MCP &amp; RAG · id a10 · Booklet section: 4.4, 4.7</sub>

</details>

### 176. Which components make an LLM application an 'agent'?

- **A.** Several models that answer the same question and a voting step that selects the best answer to show to the user
- **B.** A model that was fine-tuned on a company's documents and deployed behind a chat interface
- **C.** A model, tools, a loop that feeds tool results back, state/memory, and guardrails that limit what it may do
- **D.** A model with a very large context window and a long system prompt that describes its role

<details>
<summary>Show answer</summary>

**C.** A model, tools, a loop that feeds tool results back, state/memory, and guardrails that limit what it may do

The model proposes; the surrounding system executes, remembers and constrains.

<sub>Section: LLMs, Agents, MCP &amp; RAG · id a24 · Booklet section: 4.4</sub>

</details>

### 177. How is a many-to-many relationship implemented in a relational model?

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

### 178. Which pairing of industrial protocol and purpose is correct?

- **A.** OPC UA: name resolution in factory networks; MQTT: time synchronization of industrial controllers
- **B.** OPC UA: file transfer between office computers; MQTT: e-mail delivery between mail servers
- **C.** OPC UA: machine-to-machine communication in industry; MQTT: lightweight publish/subscribe for IoT
- **D.** OPC UA: publish/subscribe messaging for web browsers; MQTT: remote procedure calls between databases

<details>
<summary>Show answer</summary>

**C.** OPC UA: machine-to-machine communication in industry; MQTT: lightweight publish/subscribe for IoT

Relevant to industrial data systems (e.g. Factory-X uses OPC UA and the Asset Administration Shell).

<sub>Section: Networks &amp; Protocols · id n18 · Booklet section: 2.2, 3.3</sub>

</details>

### 179. What is RAG (retrieval-augmented generation)?

- **A.** Generate several candidate answers, rank them with a second model and return the highest-ranked one to the user
- **B.** Retrain the model regularly on new documents so that their content becomes part of its weights and can be recalled without context
- **C.** Retrieve relevant passages from a document collection at question time and give them to the model as context for a grounded answer
- **D.** Compress long documents into short summaries and store only the summaries so that they fit into the model's context window

<details>
<summary>Show answer</summary>

**C.** Retrieve relevant passages from a document collection at question time and give them to the model as context for a grounded answer

Introduced by Lewis et al. (2020). The model's weights stay unchanged.

<sub>Section: LLMs, Agents, MCP &amp; RAG · id a17 · Booklet section: 4.6</sub>

</details>

### 180. After starting the negotiation the Management API returned only an id. How do you learn the outcome?

- **A.** The outcome is contained in the same HTTP response, because the Management API blocks until the provider has answered with the final agreement
- **B.** The negotiation is asynchronous: poll GET …/contractnegotiations/{id} (or register a callback address for events) until the state is FINALIZED or TERMINATED
- **C.** The provider's Management API must be queried, because only the provider stores the state of a negotiation
- **D.** The data plane reports it: a successful negotiation is recognizable by the first data request returning HTTP 200

<details>
<summary>Show answer</summary>

**B.** The negotiation is asynchronous: poll GET …/contractnegotiations/{id} (or register a callback address for events) until the state is FINALIZED or TERMINATED

One of our runs showed INITIAL, REQUESTED, AGREED, VERIFIED, FINALIZED and then a contractAgreementId. Polling only sees the state of that moment.

<sub>Section: EDC in Practice · id e5 · Booklet section: 3.8.5</sub>

</details>

### 181. Which notation is commonly used to draw an information model?

- **A.** tcpdump packet traces
- **B.** HTTP response headers
- **C.** UML class diagrams
- **D.** SQL INSERT statements

<details>
<summary>Show answer</summary>

**C.** UML class diagrams

UML class diagrams show classes, attributes, relationships and cardinalities without technology details.

<sub>Section: Data, Information &amp; Models · id d7 · Booklet section: 1.4</sub>

</details>

### 182. In our F-RAG demo, why did the requester score the returned passages again?

- **A.** The language model ignores passages with scores above 0.5, so every score had to be scaled down by the requester
- **B.** Each provider scored passages in its own vector space, so the scores were not comparable across providers
- **C.** Two providers returned the same passage, so duplicates had to be found by comparing hash values
- **D.** The providers returned encrypted scores that first had to be decrypted with the session key of the contract agreement

<details>
<summary>Show answer</summary>

**B.** Each provider scored passages in its own vector space, so the scores were not comparable across providers

This is one of the two research challenges of section 6.1 of the paper: re-ranking results from heterogeneous sources.

<sub>Section: Federated AI &amp; AI Spaces · id f11 · Booklet section: 5.3, 5.6</sub>

</details>

### 183. How does the IDS Reference Architecture Model define data sovereignty?

- **A.** The legal requirement that all data of European companies must be stored in data centres inside the EU
- **B.** A natural person's or corporate entity's capability of being entirely self-determined with regard to its data
- **C.** The technical guarantee that data is encrypted at rest and in transit with keys held by its owner
- **D.** A state's exclusive right to access and regulate all data that is produced within its national territory

<details>
<summary>Show answer</summary>

**B.** A natural person's or corporate entity's capability of being entirely self-determined with regard to its data

It is about self-determination over one's data: who may use it, for what, under which conditions. Location or encryption alone is not sovereignty.

<sub>Section: Data Spaces, DSP &amp; EDC · id ds1 · Booklet section: 3.2</sub>

</details>

### 184. What does section 6.1 of 'AI Spaces' say about MCP (Model Context Protocol)?

- **A.** It is the aggregation protocol used in federated learning to combine model updates from several organizations
- **B.** It is unsuitable for data spaces, because it offers no way for a model to call external data sources at reasoning time or at any other time
- **C.** It should replace the Dataspace Protocol, because agents cannot take part in contract negotiations with connectors
- **D.** It is effective for designing next-generation connectors that let AI agents and LLMs access data spaces at reasoning time

<details>
<summary>Show answer</summary>

**D.** It is effective for designing next-generation connectors that let AI agents and LLMs access data spaces at reasoning time

"Leveraging MCP is effective in designing such connectors ... enabling flexible connectivity between AI systems and Data Spaces."

<sub>Section: The Role &amp; Research · id c8 · Booklet section: 5.6, 4.5</sub>

</details>

### 185. Before it started a negotiation, our MCP tool request_data made two checks in code. Which ones?

- **A.** The model's answer must cite a source, and the cited source must be among the chunks that were retrieved for the question
- **B.** The purpose stated by the agent must equal the purpose published with the offer, and that purpose must be within the agent's mandate
- **C.** The dataset must be smaller than the context window, and its price must be below a limit set in the system prompt
- **D.** The agent's API key must be valid, and the provider's TLS certificate must have been issued by a trusted certificate authority

<details>
<summary>Show answer</summary>

**B.** The purpose stated by the agent must equal the purpose published with the offer, and that purpose must be within the agent's mandate

If either check fails, the tool returns 'human approval required' and writes the refusal to the audit log. The provider could not verify the purpose; the consuming organization still binds its own agent to it.

<sub>Section: LLMs, Agents, MCP &amp; RAG · id a30 · Booklet section: 4.7, 3.7</sub>

</details>

### 186. You insert an order with customer_id = 999, but no such customer exists. What happens?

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

### 187. What is Federated RAG (F-RAG) according to the AI Spaces paper?

- **A.** RAG in which the language model itself is trained jointly by several organizations by means of federated averaging over many rounds
- **B.** RAG that queries several language models in parallel and returns the answer on which the majority of these models agree
- **C.** RAG in which one organization copies its partners' documents into a shared central index before any question has been asked by a user
- **D.** RAG over databases owned by several organizations; each owner decides dynamically whether a search is permitted, and nothing is centralized

<details>
<summary>Show answer</summary>

**D.** RAG over databases owned by several organizations; each owner decides dynamically whether a search is permitted, and nothing is centralized

The query goes to each distributed database; from the aggregated results the response is generated with the most relevant data.

<sub>Section: Federated AI &amp; AI Spaces · id f9 · Booklet section: 5.3</sub>

</details>

### 188. What does the 'Open Source' task in the ad include besides developing open-source software?

- **A.** Contributing to international standards for sovereign data exchange and AI-based applications
- **B.** Auditing the open-source dependencies of industry partners for licence compliance problems
- **C.** Selling commercial licences and support contracts for software developed at the institute
- **D.** Translating the documentation of existing open-source projects into German for local partners

<details>
<summary>Show answer</summary>

**A.** Contributing to international standards for sovereign data exchange and AI-based applications

"... wirkst an internationalen Standards für den souveränen Datenaustausch und KI-basierte Anwendungen mit." In practice this points to Eclipse projects such as EDC and the Dataspace Protocol (our inference).

<sub>Section: The Role &amp; Research · id c3 · Booklet section: 0.1, Appendix B</sub>

</details>

### 189. What are DCAT and ODRL?

- **A.** Transport protocols standardized by the IETF for moving large datasets and policy files between connectors
- **B.** Eclipse projects that implement a catalog server and a policy engine as reusable Java components
- **C.** W3C vocabularies (information models) for data catalogs and usage policies, used by the Dataspace Protocol
- **D.** ISO standards for the classification of industrial products and for country and currency codes

<details>
<summary>Show answer</summary>

**C.** W3C vocabularies (information models) for data catalogs and usage policies, used by the Dataspace Protocol

DCAT describes datasets/catalogs; ODRL expresses permissions, prohibitions and duties.

<sub>Section: Data, Information &amp; Models · id d13 · Booklet section: 1.4, 3.5</sub>

</details>

### 190. Provider and consumer logged different ids for the same negotiation. Why?

- **A.** The id is hashed with each connector's private key before it is written to the log
- **B.** A new id is generated every time the Management API is polled for the current state or when the logs are written to disk
- **C.** The provider numbers negotiations per asset and the consumer numbers them per day
- **D.** Each side assigns its own process id (consumerPid / providerPid); EDC stores the counterparty's id as correlationId

<details>
<summary>Show answer</summary>

**D.** Each side assigns its own process id (consumerPid / providerPid); EDC stores the counterparty's id as correlationId

Every DSP message after the first carries both pids so each side can find its own process.

<sub>Section: EDC in Practice · id e7 · Booklet section: 3.8.5, 3.5.2</sub>

</details>

### 191. ON DELETE RESTRICT vs. ON DELETE CASCADE?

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

### 192. What distinguishes a next-generation connector (section 6.1 of the paper) from today's connectors?

- **A.** It replaces contract negotiation by a fixed price list, so that agents can buy data from any provider without any usage policy at all
- **B.** It lets AI systems retrieve data dynamically at the reasoning phase, instead of static data provisioning for a learning phase
- **C.** It removes the control plane, so that agents talk to a provider's data plane without an agreement
- **D.** It moves all participants' data into one shared vector database that every agent may query without having concluded a contract

<details>
<summary>Show answer</summary>

**B.** It lets AI systems retrieve data dynamically at the reasoning phase, instead of static data provisioning for a learning phase

Design needs named in the paper: AI-interpretable data descriptions, connection control mechanisms and access policy management.

<sub>Section: Federated AI &amp; AI Spaces · id f21 · Booklet section: 5.6</sub>

</details>

### 193. Which primitives can an MCP server expose?

- **A.** Tools, resources and prompts
- **B.** Tables, views and indexes
- **C.** Queues, topics and partitions
- **D.** Assets, policies and contracts

<details>
<summary>Show answer</summary>

**A.** Tools, resources and prompts

Tools: functions the model may call. Resources: data to read. Prompts: reusable prompt templates.

<sub>Section: LLMs, Agents, MCP &amp; RAG · id a14 · Booklet section: 4.5</sub>

</details>

### 194. An offer id in the real catalog was 'MQ==:YXNzZXRJZA==:…'. What does it encode?

- **A.** The protocol version, the transfer format and the data plane's port
- **B.** A hash of the policy, a hash of the dataset and a digital signature
- **C.** The consumer's DID, the provider's DID and the expiry date of the offer in the catalog entry
- **D.** Base64 of the contract definition id ('1'), the asset id ('assetId') and a random UUID

<details>
<summary>Show answer</summary>

**D.** Base64 of the contract definition id ('1'), the asset id ('assetId') and a random UUID

The third part changes between catalog requests, so always use the offer id from a fresh catalog.

<sub>Section: EDC in Practice · id e3 · Booklet section: 3.8.6</sub>

</details>

### 195. What are the data units called at transport, internet and link layer?

- **A.** Frame, segment, packet
- **B.** Packet, frame, segment
- **C.** Segment, packet, frame
- **D.** Message, message, message

<details>
<summary>Show answer</summary>

**C.** Segment, packet, frame

TCP segment (UDP datagram), IP packet, Ethernet frame.

<sub>Section: Networks &amp; Protocols · id n3 · Booklet section: 2.3</sub>

</details>

### 196. RAG vs. fine-tuning?

- **A.** RAG changes the model's weights with every retrieved document; fine-tuning supplies knowledge at query time only through the context window
- **B.** RAG supplies knowledge at query time without changing the model; fine-tuning changes the model's weights through additional training
- **C.** RAG works only with open-source models; fine-tuning works only with models offered through a commercial API
- **D.** RAG and fine-tuning are two names for the same technique; the terms differ only between research communities

<details>
<summary>Show answer</summary>

**B.** RAG supplies knowledge at query time without changing the model; fine-tuning changes the model's weights through additional training

RAG suits changing or access-controlled knowledge, because documents and permissions can be updated without retraining.

<sub>Section: LLMs, Agents, MCP &amp; RAG · id a23 · Booklet section: 4.6, 4.2</sub>

</details>

### 197. What is the PostgreSQL equivalent of a BLOB (binary large object)?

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

### 198. According to RFC 3444, what is an information model?

- **A.** A statistical model that is trained on documents in order to extract entities and their relationships
- **B.** A conceptual model of objects, attributes, relationships and their meaning, independent of implementation and protocol
- **C.** A machine-readable list of the endpoints, methods and status codes that a web service offers to its clients over the network
- **D.** A technology-specific description of tables, columns, data types and constraints for one database product

<details>
<summary>Show answer</summary>

**B.** A conceptual model of objects, attributes, relationships and their meaning, independent of implementation and protocol

Information models live at the conceptual level; data models are lower-level and implementation/technology-specific.

<sub>Section: Data, Information &amp; Models · id d4 · Booklet section: 1.4</sub>

</details>

### 199. Which header do routers use to forward a packet?

- **A.** The HTTP Host header (domain name)
- **B.** The TCP header (destination port)
- **C.** The IP header (destination address)
- **D.** The Ethernet header (source MAC address)

<details>
<summary>Show answer</summary>

**C.** The IP header (destination address)

Routers do not see HTTP content, especially not when it is encrypted by TLS.

<sub>Section: Networks &amp; Protocols · id n12 · Booklet section: 2.7, 2.3</sub>

</details>

### 200. What does 'interoperability' mean in data exchange?

- **A.** Both systems are written in the same programming language and use the same database
- **B.** Data can be transferred quickly because both systems are in the same data centre
- **C.** Each system keeps a full copy of the other system's data and synchronizes it nightly
- **D.** Systems can not only exchange data but also interpret it with the same meaning

<details>
<summary>Show answer</summary>

**D.** Systems can not only exchange data but also interpret it with the same meaning

Receiving bytes is not enough; both sides must understand them identically. The European Interoperability Framework names four layers: legal, organisational, semantic and technical.

<sub>Section: Data, Information &amp; Models · id d9 · Booklet section: 1.8</sub>

</details>

### 201. Which statement matches the contract terms in the ad?

- **A.** 39 hours/week, initially limited to 3 years, part-time possible, pay group E13 guaranteed
- **B.** 38.5 hours/week, initially limited to 2 years, full-time only, salary individually negotiated
- **C.** 39 hours/week, initially limited to 2 years, part-time possible, pay according to TVöD
- **D.** 40 hours/week, permanent from the first day, part-time not possible, pay according to TV-L

<details>
<summary>Show answer</summary>

**C.** 39 hours/week, initially limited to 2 years, part-time possible, pay according to TVöD

"Die wöchentliche Arbeitszeit beträgt 39 Stunden. Die Stelle ist zunächst auf 2 Jahre befristet und kann auch in Teilzeit besetzt werden ... TVöD." No pay group is stated.

<sub>Section: The Role &amp; Research · id c5 · Booklet section: 0.1</sub>

</details>

### 202. Control plane vs. data plane?

- **A.** Control plane: catalog, negotiation, policies, transfer state. Data plane: executes the actual data transfer
- **B.** Control plane: handles identity and credentials. Data plane: handles catalog, negotiation and policies
- **C.** Control plane: the user interface for administrators. Data plane: the database that stores assets and policies
- **D.** Control plane: the consumer's side of a transfer. Data plane: the provider's side of the same transfer

<details>
<summary>Show answer</summary>

**A.** Control plane: catalog, negotiation, policies, transfer state. Data plane: executes the actual data transfer

They scale separately. In current EDC the data plane is a separate application directed through the Data Plane Signaling protocol.

<sub>Section: Data Spaces, DSP &amp; EDC · id ds13 · Booklet section: 3.8.1</sub>

</details>

### 203. Which statements about a DSP catalog are required by the specification?

- **A.** A catalog is identical for all requesters; each dataset must list its price and the name of its owner
- **B.** A catalog contains the data itself; each dataset must have exactly one policy and exactly one distribution
- **C.** A catalog may contain zero datasets; each dataset must have at least one hasPolicy (offer) and at least one distribution
- **D.** A catalog must contain at least one dataset; a dataset may have a policy, and distributions are optional metadata for the dataset

<details>
<summary>Show answer</summary>

**C.** A catalog may contain zero datasets; each dataset must have at least one hasPolicy (offer) and at least one distribution

Zero datasets is normal when the requester's credentials satisfy no offer.

<sub>Section: Data Spaces, DSP &amp; EDC · id ds30 · Booklet section: 3.5.1</sub>

</details>

### 204. How does a connector announce which DSP versions it supports?

- **A.** Through a 'version' claim inside its self-issued ID token
- **B.** Through a TXT record in the DNS zone of its domain
- **C.** Through a metadata endpoint ending in /.well-known/dspace-version
- **D.** Through an ALPN extension during the TLS handshake

<details>
<summary>Show answer</summary>

**C.** Through a metadata endpoint ending in /.well-known/dspace-version

The real EDC run used the versioned path /protocol/2025-1 and protocol id dataspace-protocol-http:2025-1.

<sub>Section: Data Spaces, DSP &amp; EDC · id ds32 · Booklet section: 3.5, 3.8.6</sub>

</details>

### 205. How does the model know which tools exist and how to call them?

- **A.** The model inspects the application's source code at runtime and discovers the available functions itself
- **B.** The tools are part of the model's training data, so it already knows every API that it is allowed to use
- **C.** Each tool is described in the request with a name, a natural-language description and a JSON Schema for its input
- **D.** The application fine-tunes the model on example calls before each conversation so that it learns the tools

<details>
<summary>Show answer</summary>

**C.** Each tool is described in the request with a name, a natural-language description and a JSON Schema for its input

Good descriptions matter: they are the model's only documentation of the tool.

<sub>Section: LLMs, Agents, MCP &amp; RAG · id a6 · Booklet section: 4.3</sub>

</details>

### 206. Which requirement is only 'ideally' (nice to have) in the ad?

- **A.** Container, cloud or DevOps knowledge
- **B.** Software development experience
- **C.** A Master's or Diplom degree
- **D.** Very good German and English

<details>
<summary>Show answer</summary>

**A.** Container, cloud or DevOps knowledge

"Idealerweise Kenntnisse in Container-, Cloud- oder DevOps-Technologien". The others are core requirements.

<sub>Section: The Role &amp; Research · id c4 · Booklet section: 0.1, Appendix B</sub>

</details>

### 207. What is deserialization?

- **A.** Decrypting a message that was encrypted with the receiver's public key
- **B.** Removing the serial numbers from records before they are sent to another system for processing
- **C.** Deleting duplicate rows that were created when a request was sent twice
- **D.** Reconstructing in-memory data from a serialized text or byte format, e.g. json.loads()

<details>
<summary>Show answer</summary>

**D.** Reconstructing in-memory data from a serialized text or byte format, e.g. json.loads()

Serialization and deserialization must use the same format on both sides.

<sub>Section: Data, Information &amp; Models · id d14 · Booklet section: 1.7</sub>

</details>

### 208. In DCP, what is a Self-Issued ID Token?

- **A.** An opaque token created by the provider's data plane that gives access to one running transfer
- **B.** A TLS client certificate that identifies the connector's server by its domain name and public key
- **C.** A JWT signed by the participant itself, with iss = sub = its DID, an audience, expiry and a jti against replay
- **D.** A password issued by the dataspace authority that the participant sends in the Authorization header of each request

<details>
<summary>Show answer</summary>

**C.** A JWT signed by the participant itself, with iss = sub = its DID, an audience, expiry and a jti against replay

The verifier resolves the DID document to get the public key and checks signature, aud, exp and jti. Our test: wrong key → 401, same token twice → 401.

<sub>Section: Data Spaces, DSP &amp; EDC · id ds19 · Booklet section: 3.6.3</sub>

</details>

### 209. EDC Management API vs. DSP (protocol) API?

- **A.** Management API: an older version of the protocol kept for compatibility. DSP API: its successor; a connector offers one of the two, never both
- **B.** Management API: used by consumers to request data. DSP API: used by providers to publish data; both are exposed to the internet in the same way
- **C.** Management API: the endpoints that partner companies call to manage their contracts. DSP API: internal interface used only by the connector's own data plane
- **D.** Management API: internal REST interface for the organization's own applications, never exposed to the internet. DSP API: the endpoints other connectors call

<details>
<summary>Show answer</summary>

**D.** Management API: internal REST interface for the organization's own applications, never exposed to the internet. DSP API: the endpoints other connectors call

Through the Management API you create assets, policy definitions and contract definitions and start negotiations/transfers.

<sub>Section: Data Spaces, DSP &amp; EDC · id ds14 · Booklet section: 3.8.2</sub>

</details>

### 210. In EDC, which three things does a provider create through the Management API before anything appears in its catalog?

- **A.** A catalog, a negotiation and a transfer process
- **B.** A DID document, a credential and an ID token
- **C.** An asset, a policy definition and a contract definition
- **D.** A data plane, an EDR and a callback address

<details>
<summary>Show answer</summary>

**C.** An asset, a policy definition and a contract definition

Sample calls: POST /management/v3/assets, /policydefinitions, /contractdefinitions.

<sub>Section: EDC in Practice · id e1 · Booklet section: 3.8.3, 3.8.6</sub>

</details>

### 211. Why is 'the raw data never leaves' not a sufficient privacy guarantee in federated learning?

- **A.** The coordinator always keeps a hidden copy of every client's raw data, which it needs for debugging and error analysis
- **B.** Model updates can leak information: parts of the training data can be reconstructed from gradients or weights
- **C.** TLS cannot be used between clients and coordinator, so the weights always travel in plain text
- **D.** Federated learning requires all clients to publish their complete data sets after the final training round has ended

<details>
<summary>Show answer</summary>

**B.** Model updates can leak information: parts of the training data can be reconstructed from gradients or weights

Hence additional protection such as secure aggregation and differential privacy.

<sub>Section: Federated AI &amp; AI Spaces · id f5 · Booklet section: 5.2</sub>

</details>

### 212. Client seq = 3156696805 sends 93 bytes. The server replies ack = 3156696898. What does the ack number mean?

- **A.** It is a random security number
- **B.** The next byte the server expects; all 93 bytes arrived
- **C.** The server received 3,156,696,898 bytes in total
- **D.** The server is asking for retransmission

<details>
<summary>Show answer</summary>

**B.** The next byte the server expects; all 93 bytes arrived

3156696805 + 93 = 3156696898. ACK numbers acknowledge bytes, not packets.

<sub>Section: Networks &amp; Protocols · id n7 · Booklet section: 2.4</sub>

</details>

### 213. Docker image vs. container?

- **A.** An image is a snapshot of the screen of the application; a container is the folder in which snapshots are kept
- **B.** An image is a running instance; a container is the registry in which such instances are stored and distributed to other teams
- **C.** An image is the Compose file; a container is the network that connects the services which are defined in that file
- **D.** An image is the read-only template with the application and its dependencies; a container is a running instance of it

<details>
<summary>Show answer</summary>

**D.** An image is the read-only template with the application and its dependencies; a container is a running instance of it

A Dockerfile describes how to build the image; Docker Compose starts several containers together.

<sub>Section: Engineering, Research &amp; the Case · id g8 · Booklet section: 6.3</sub>

</details>

### 214. What does DEFAULT do in a column definition?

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

### 215. What are the parts of an HTTP request?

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
