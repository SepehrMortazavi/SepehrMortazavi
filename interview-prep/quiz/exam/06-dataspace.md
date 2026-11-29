# Data Spaces, DSP & EDC

Sovereignty, roles, Dataspace Protocol, identity (DCP), policies (ODRL), EDC architecture.

33 questions. Choose an answer, then open "Show answer".

---

### 1. How does the IDS Reference Architecture Model define data sovereignty?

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

### 2. What is a dataspace according to the terminology used by the Dataspace Protocol (from ISO/IEC 20151)?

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

### 3. In DSP terminology, what is a 'Participant Agent'?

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

### 4. Which three protocols make up the Dataspace Protocol?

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

### 5. Does the Dataspace Protocol itself move the data?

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

### 6. Which is the short 'happy path' of the DSP contract negotiation state machine?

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

### 7. Who sends the ContractAgreementMessage?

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

### 8. Provider and consumer disagree about the state of a negotiation. What does the specification require?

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

### 9. Why does a ContractRequestMessage carry a callbackAddress?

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

### 10. What are the states of the DSP transfer process?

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

### 11. What must a TransferRequestMessage reference?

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

### 12. Push vs. pull transfer?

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

### 13. Control plane vs. data plane?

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

### 14. EDC Management API vs. DSP (protocol) API?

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

### 15. In EDC, what does a contract definition do?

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

### 16. Access policy vs. contract policy in EDC?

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

### 17. Why can two companies get different catalogs from the same provider?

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

### 18. What do the three roles Issuer, Holder and Verifier mean for verifiable credentials?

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

### 19. In DCP, what is a Self-Issued ID Token?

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

### 20. What is a DID (decentralized identifier)?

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

### 21. Which elements make up an ODRL rule as used in DSP offers?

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

### 22. A policy says 'use only for production planning'. What can the provider's connector technically guarantee after the data has been delivered?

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

### 23. What do the Federated Catalog and the Identity Hub do in EDC?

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

### 24. EDC's documentation advises against modelling each of a million parts as its own asset. Why?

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

### 25. What is the Policy Monitor in EDC for?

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

### 26. Which organization maintains EDC, the Dataspace Protocol and DCP today?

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

### 27. How does a verifier find a participant's Credential Service in DCP?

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

### 28. What is the Secure Token Service (STS) in DCP?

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

### 29. Why must the 'aud' claim of a self-issued ID token be the verifier's DID?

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

### 30. Which statements about a DSP catalog are required by the specification?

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

### 31. Which fields must a DSP Agreement contain?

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

### 32. How does a connector announce which DSP versions it supports?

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

### 33. In which three ways is DCP decentralized?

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
