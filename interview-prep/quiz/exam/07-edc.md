# EDC in Practice

Real run of the EDC samples: Management API calls, states, EDR, data plane, policy enforcement.

18 questions. Choose an answer, then open "Show answer".

---

### 1. In EDC, which three things does a provider create through the Management API before anything appears in its catalog?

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

### 2. The asset in the sample has a dataAddress with a baseUrl. What is it, and who sees it?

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

### 3. An offer id in the real catalog was 'MQ==:YXNzZXRJZA==:…'. What does it encode?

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

### 4. You POST a 'ContractRequest' to the consumer's Management API. What happens on the wire between the connectors?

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

### 5. After starting the negotiation the Management API returned only an id. How do you learn the outcome?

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

### 6. The connector logs showed states such as REQUESTING, AGREEING, VERIFYING and FINALIZING. What are they?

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

### 7. Provider and consumer logged different ids for the same negotiation. Why?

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

### 8. What is an EDR (Endpoint Data Reference) in a consumer-pull transfer?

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

### 9. The EDR token decoded to header {alg: RS256} and payload {iss: provider, aud: consumer, sub: provider, iat, jti}. What does this tell you?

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

### 10. Which responses did the real EDC data plane give?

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

### 11. With the documented sample asset the final fetch returned 502 'Failed to contact backend service'. What does that mean?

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

### 12. In the policy sample the offer required 'location eq eu'. What happened when the consumer's region was 'us'?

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

### 13. What is a policy scope in EDC?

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

### 14. What is a policy function in EDC?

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

### 15. Which statement about the Management API version is correct for current EDC?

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

### 16. In the provider-push run, what did the consumer put into the transfer request, and how did the transfer end?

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

### 17. The catalog entry listed two distributions: HttpData-PULL and HttpData-PUSH. What does a distribution express?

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

### 18. How should you honestly describe EDC experience gained from this preparation?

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
