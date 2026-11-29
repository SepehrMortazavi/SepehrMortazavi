# Concepts I prepared

## What is RAG? / Was ist RAG?
Retrieval-Augmented Generation: at question time, relevant passages are retrieved from a document collection and given to the language model as context, so that the answer is based on them. The model weights do not change. Pipeline: split documents into chunks, turn each chunk into an embedding vector, store the vectors in a vector database, embed the question, retrieve the top-k most similar chunks (cosine similarity), build a prompt with the passages and their ids, and let the model answer from them and cite them. This demo is exactly that.

## Why chunking, and why overlap? / Warum Chunking?
A model cannot read a whole archive, and one vector per large document is too coarse. Small chunks make retrieval precise. A fact that falls on a chunk boundary can be cut in half, so chunks can overlap. In a small RAG demo I studied, a sentence was cut at a chunk boundary and the model reported that the source ended mid-sentence. Chunk size, overlap and k all affect quality.

## What is an embedding and what is a vector database? / Embedding und Vektordatenbank?
An embedding maps text to a vector so that texts with similar meaning are close together. A vector database such as Chroma stores the vectors with the text and metadata and finds the nearest ones quickly. Dense neural embeddings capture meaning; sparse methods such as TF-IDF only match words.

## RAG or fine-tuning? / RAG oder Fine-Tuning?
RAG gives knowledge at question time. It suits knowledge that changes or has access rights, and it can cite sources. Fine-tuning changes the model weights and suits behaviour or style. Prompting only adds instructions and examples to the input.

## How do you evaluate a RAG system? / Evaluation?
Retrieval: is the right chunk among the first k results (Recall@k). Answer: groundedness (is it supported by the sources), correct citations and correctness. Also leakage to unauthorised users, latency and cost. This demo includes a small script that measures Recall@k on test questions.

## What is an AI agent? / Was ist ein KI-Agent?
A language model that uses tools in a loop: the model requests a function call in a structured form, the application checks permissions and executes it, returns the result, and the model decides on the next step until the task is done. In a workflow the code fixes the steps, in an agent the model decides. Start with the simplest solution and use an agent only if the steps cannot be predicted. Limits belong in code, not in the prompt: least privilege, human approval for critical actions and an audit log.

## What is agentic RAG? / Agentisches RAG?
The model itself decides whether and what to search, by calling a search tool, possibly several times with rewritten queries. This demo has an agent mode where the model gets a search_knowledge tool. Classic RAG always retrieves once.

## What is MCP, and how does it differ from DSP and A2A? / MCP, DSP, A2A?
The Model Context Protocol standardises how an AI application discovers and calls tools and reads resources (JSON-RPC 2.0, hosts, clients and servers). The Dataspace Protocol connects the connectors of two organisations with catalog, contract negotiation and transfer. A2A is for delegating work between agents. They complement each other: an agent can use MCP to drive a connector, and the connectors talk DSP.

## What is federated learning? / Föderiertes Lernen?
A shared model is trained on the data of several parties while the raw data stays where it is. Each organisation trains locally, a coordinator averages the weights weighted by sample count (FedAvg) and the next round starts from the result. Updates can still leak information, so secure aggregation and differential privacy are used.

## What is federated RAG? / Federated RAG?
RAG over databases owned by several organisations. The query goes to each distributed database, each owner decides whether a search is permitted, and the best results are aggregated for the model. Nothing is centralised. Challenges are predicting which databases hold relevant data and re-ranking results from different embedding spaces. In a small simulation I studied, a provider whose policy did not allow the stated purpose simply did not answer, and the system continued with the others.

## What is a data space and what is data sovereignty? / Datenraum und Datensouveränität?
A data space is an environment for trusted data sharing based on an agreed governance framework, policies, semantic models and standard protocols. It is not a product or a central database. Data stays with its owner, only the rules are shared. Data sovereignty means the owner decides who may use the data and under which conditions.

## What does the Dataspace Protocol define? / Dataspace Protocol?
Three state machines: catalog, contract negotiation (REQUESTED, OFFERED, ACCEPTED, AGREED, VERIFIED, FINALIZED, TERMINATED) and transfer process (REQUESTED, STARTED, SUSPENDED, COMPLETED, TERMINATED). Messages are JSON-LD, policies are ODRL, and the protocol itself does not move the data: a data plane does.

## Which role do ODRL, DCP and EDC play? / ODRL, DCP, EDC?
ODRL expresses policies as permissions, prohibitions and duties with constraints. The Decentralized Claims Protocol handles identity with DIDs, verifiable credentials and self-issued ID tokens, without a central identity provider. The Eclipse Dataspace Components implement the protocols with a control plane (catalog, negotiation, policy evaluation) and a data plane that transfers the data.

## Can a policy guarantee how data is used after delivery? / Kann eine Policy die Nutzung garantieren?
Access can be controlled technically before delivery. Usage after delivery cannot be controlled by the provider alone: it depends on enforcement at the consumer, contracts and audits. That is the difference between access control and usage control. A constraint like purpose is hard to verify technically and has to be narrowed to something checkable, for example a specific application.

## How does Keycloak-style identity differ from DCP? / Zentrale und dezentrale Identität?
In the projects where I used Keycloak it is a central identity provider: it issues the tokens, an outage stops all logins, and it sees who talks to whom. In the Decentralized Claims Protocol each participant has a DID and signs its own ID token, holds its credentials itself and presents verifiable credentials, so there is no single point of failure and no central party that sees every interaction. In both cases the receiver verifies a signature and reads claims; what differs is who vouches for the claims and where trust is anchored.

## How are roles in my projects related to ODRL policies? / Rollen und Policies?
Roles and claims in a JWT (for example an owner role and a tenant claim) are a form of role-based and attribute-based access control: they decide who may call which endpoint, before data is delivered. ODRL policies in a data space express usage conditions as permissions, prohibitions and duties with constraints on actor, environment or time, and are evaluated during catalog, negotiation and transfer. Access control is the part both share; usage control after delivery is what policies add and what is hard to enforce.

## What is the difference between an information model and a data model? / Informationsmodell und Datenmodell?
The information model describes meaning independently of technology: which things exist, with which properties and relations, usually in UML and based on standards such as the Asset Administration Shell. The data model implements it for a concrete technology: tables, data types, keys and constraints in PostgreSQL, or a JSON Schema. One information model can have several data models.

## What does the AI Spaces whitepaper say? / AI Spaces?
It describes three patterns of cross-organisational AI: collaborative model development with federated learning, inter-organisational inference with federated RAG, and cooperation of autonomous agents across organisations. Interoperability shifts from the data layer to the interaction layer: how AI systems request information, delegate tasks and negotiate access. Three institutional conditions are named: incentive design, technology standardisation and quality management with an AI bill of materials. Section 6.1 asks for next-generation connectors that let agents fetch data dynamically while reasoning, and names MCP as an approach.

## What did your agent prototype show? / Was zeigte Ihr Prototyp?
With AI assistance I built and traced a small prototype: an agent uses an MCP server with two tools to query the catalog and request data from an EDC connector through its Management API. The connector rejected a policy with a purpose constraint, because no policy function was registered for it. I published the purpose as an asset property and checked it in the consumer-side code. The agent may only accept contracts for an approved purpose, everything else returns human approval required and is logged. The open question is how an agent proves its mandate.

## How could an agent's mandate be expressed? / Mandat eines Agenten?
Three options: local configuration at the consumer, which is simple but invisible to the provider; a credential the organisation issues to its agent, which can be verified with the same mechanisms as in DCP but has no standard format yet; or a declared purpose in the request that the provider checks with a policy function, where the purpose itself cannot be proven.
