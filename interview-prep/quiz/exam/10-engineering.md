# Engineering, Research & the Case

Architecture, resilience, testing, containers, CI/CD, open source, standards, design science, the final case.

17 questions. Choose an answer, then open "Show answer".

---

### 1. How does ISO/IEC/IEEE 42010 define the architecture of a system?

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

### 2. Why are control plane and data plane (or, in the thesis, application service and model service) separated?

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

### 3. What is an ADR (architecture decision record)?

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

### 4. Why should automatic retries be limited to idempotent operations?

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

### 5. Which pairing of test level and example is correct?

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

### 6. Why do systems with a language model need evaluations (evals) in addition to classic tests?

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

### 7. Container vs. virtual machine?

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

### 8. Docker image vs. container?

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

### 9. What is continuous integration (CI)?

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

### 10. Which three kinds of data make a system observable?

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

### 11. Permissive vs. copyleft licences, and which does EDC use?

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

### 12. Which three parts does a technical standard typically have?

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

### 13. Which steps does the design science research process (Peffers et al., 2007) have?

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

### 14. Which group consists only of W3C standards used in data spaces?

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

### 15. In the booklet's case, why does the agent use an MCP server instead of calling the Management API directly?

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

### 16. EDC rejected our policy with a 'purpose' constraint. What is the proper solution in a real project?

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

### 17. Which statement about the design options for an agent's mandate is correct?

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
