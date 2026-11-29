# Federated AI & AI Spaces

Federated learning, F-RAG, multi-agent collaboration, AI BOM, next-generation connectors.

24 questions. Choose an answer, then open "Show answer".

---

### 1. What is federated learning?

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

### 2. What does the coordinator do in the aggregation step of federated averaging (FedAvg)?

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

### 3. What did our FedAvg run with three organizations show?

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

### 4. Horizontal vs. vertical federated learning?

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

### 5. Why is 'the raw data never leaves' not a sufficient privacy guarantee in federated learning?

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

### 6. Which two techniques protect model updates in federated learning?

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

### 7. What is DeFedOblivio?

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

### 8. What is free-riding in federated learning, according to the AI Spaces paper?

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

### 9. What is Federated RAG (F-RAG) according to the AI Spaces paper?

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

### 10. What is the basic difference between federated learning and F-RAG?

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

### 11. In our F-RAG demo, why did the requester score the returned passages again?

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

### 12. In our F-RAG demo the third organization did not answer. Why, and what happened?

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

### 13. Which three constraints does the paper name for multi-agent collaboration across organizations?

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

### 14. What does the Secure Inter-Agent Gateway do?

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

### 15. Why does the paper say communication encryption alone is insufficient between organizations' agents?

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

### 16. What is Digital Rehearsal?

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

### 17. What is the idea of Optimization under Incomplete Information?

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

### 18. Which layers does the AI Spaces structure (Figure 5 of the paper) have?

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

### 19. How does the focus of interoperability shift with AI Spaces, according to the paper?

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

### 20. Which three layers of information does a practical AI BOM integrate, according to the paper?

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

### 21. What distinguishes a next-generation connector (section 6.1 of the paper) from today's connectors?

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

### 22. Which two research challenges does section 6.1 of the paper name?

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

### 23. Which use case of the paper is an example of pattern 2 (inter-organizational inference with F-RAG)?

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

### 24. In our proposal-response demo, what did the carrier agents reveal to the shipper?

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
