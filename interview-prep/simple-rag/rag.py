"""
Tiny RAG chatbot about me. ONE file.
Chroma = vector database, Ollama = small local language model, no cloud.

Setup (once):
    pip install chromadb requests
    ollama pull llama3.2:3b          # the small language model that writes the answer
    ollama pull nomic-embed-text     # the model that turns text into vectors
Run:
    python rag.py
"""
import json
import os
import requests

os.environ["ANONYMIZED_TELEMETRY"] = "False"      # keep Chroma quiet
import chromadb

OLLAMA = os.environ.get("OLLAMA_URL", "http://localhost:11434")
LLM = "llama3.2:3b"
EMBED_MODEL = "nomic-embed-text"

# ---------------------------------------------------------------- 1. MY INFORMATION
# One paragraph = one chunk. Edit freely; start each paragraph with a short topic.
MY_INFO = """
About me: Seyed Sepehr Mortazavi. I studied Digital Technologies (M.Sc.) at TU Clausthal from 2023 to 2026 with a focus on AI engineering and MLOps. Before that I studied mechanical engineering in Iran.

Languages (Sprachen): Persian is my native language, German is C1, English is B2.

Current job (aktuell): since August 2025 research assistant (wissenschaftliche Hilfskraft) at Ostfalia University of Applied Sciences. I supervise bachelor project groups in robotics and AI (reinforcement learning, vision-language models), deploy AI and software components on GDPR-compliant (DSGVO) Linux servers, maintain the lab and server infrastructure and keep documentation in GitLab.

Award: first place at TUniCorn 2025 (TU Clausthal innovation competition) with CellCore, an automated environment for living-cell research. The team won 1,000 euros and submitted an EXIST application.

Master's thesis (Masterarbeit): a GDPR-compliant, on-premise platform for cell segmentation with Cellpose. Microscopy images never leave the lab network. The focus of the thesis is running this AI application on Kubernetes. My contribution is architecture, deployment and operation, not a new model: I did not train Cellpose.

Thesis architecture: three services: an app (Gradio and FastAPI), a model service (FastAPI and Cellpose, internal only) and PostgreSQL 16. They communicate over REST/HTTP. Passwords are hashed with bcrypt.

Kubernetes in my thesis: a Helm chart for a MicroK8s cluster with a GPU node. Deployments for app, model and database, ClusterIP services, an Ingress with TLS from cert-manager, a Secret for the database password, a PersistentVolumeClaim for PostgreSQL (strategy Recreate, because a ReadWriteOnce volume blocks rolling updates), an init container that waits for the database, startup/readiness/liveness probes (the model gets about five minutes to load its weights), and GPU scheduling with nvidia.com/gpu and a toleration.

Kubernetes problem I solved: my first memory limit for the model pod was too high, so the pod stayed Pending and Helm failed with a timeout, although it was really a scheduling problem. I set a realistic 16 GiB limit.

CI/CD in my thesis: a GitLab CI pipeline with four stages. test (31 unit tests with a stubbed model), build (images built with Kaniko, the model image tagged by a hash of its sources so it is not pulled again), deploy (helm upgrade --install) and verify (pod status, logs, health check).

Thesis evaluation (honest): I checked segmentation results by visual inspection only. I did not compute IoU, average precision or Dice, and the timing numbers are indicative observations on an NVIDIA A40 GPU, not a controlled benchmark. A proper benchmark is listed as future work.

Security in the thesis: bcrypt password hashes, the database password as Kubernetes Secret from a protected GitLab variable, security headers, generic error messages, upload validation (file extension and MIME type, 50 MB limit, maximum resolution).

Why the model service is separate: it needs a GPU, loads weights at start and its image is about 6.8 GB, while the app is light. Separate services can be deployed and scaled independently, similar to control plane and data plane in data spaces.

Authentication experience: I used Keycloak as identity provider with OpenID Connect (authorization code flow with PKCE), validated JWT tokens in an ASP.NET Core API, mapped realm roles to authorization policies, used a tenant claim for multi-tenant isolation and called the Keycloak admin API.

Multi-tenant platform: I built a multi-tenant web platform with ASP.NET Core, Blazor and PostgreSQL where every organisation sees only its own data. Integration tests check that without login nothing is readable and that data reaches only its own tenant. An audit log records every change with actor and IP, and a connector application pushes data with API keys that are stored only as hashes.

Gateways and reverse proxies: Traefik as the only public entry (TLS with Let's Encrypt, routing by host and path, security headers, rate limits, IP allow-list for the admin console) and Nginx as edge and load balancer. In a microservice system I built an API gateway that validates the token and forwards a signed internal identity to six services, each with its own database.

Privacy by design: data minimisation (booking mails stored without address, phone, e-mail or payment data), encrypted private answers and notes, secrets mounted as files, audit events for privileged actions, per-user rate limits and a CI check that the service databases are isolated from each other.

Docker Compose or Kubernetes: for a small clinic platform I deliberately chose Docker Compose, because it can be audited, backed up and restored without a Kubernetes control plane, and I designed it so a later move is possible (stateless containers, health endpoints, one database identity per service). Kubernetes pays off with multi-host failover or automatic scaling. In my thesis it fits because of the GPU and the existing cluster.

Supply-chain CI/CD: GitHub Actions pinned to commit SHAs, vulnerability and secret scanning, images for AMD64 and ARM64 with SBOM and provenance attestations, immutable tags instead of latest, and a manual production deployment with required reviewers and rollback.

Programming languages: Python is my main language (FastAPI, Django, data and ML). I also built services in C# (ASP.NET Core, Blazor) and in TypeScript and JavaScript (Node.js, React, Next.js) and use SQL with PostgreSQL. No Java project yet.

3D-print management system: a group project at the university with Django, PostgreSQL, Celery, PrusaSlicer automation and OctoPrint monitoring. It is in use, manages up to six printers and cut manual preparation by about 40 percent.

Robotics: reinforcement learning for a robot arm in simulation (ROS2, Gazebo, MuJoCo), about 85 percent success over more than 1,000 episodes, and a Django-based control app for SO-101 robot arms with teleoperation and imitation learning.

Other projects: Church OS (a live platform with Next.js, PostgreSQL, Docker and Nginx), a satellite change-detection tool (NDVI, SAR, OpenCV, GDAL) and a sustainable 3D-printing study (up to 20 percent energy saving potential).

Skills: Python (very good), SQL (good), Docker, Kubernetes, Helm, GitLab CI, Linux, PyTorch, OpenCV, FastAPI, Django, REST, PostgreSQL, ROS2. Currently learning: vision-language models, AWS/Azure, MLflow.

What I have not done: no Java project yet, no project experience with data spaces or the Eclipse Dataspace Components, no production LLM application, no scientific publication, no contribution to the Eclipse projects yet. I studied the concepts and built small prototypes with AI assistance.

AI coding assistants: I work with them, including role-based agents (development, DevOps, Kubernetes, documentation) with conventions and an architecture rule that forbids changing the API contract. I decide the architecture and review and test the result.

What is RAG: Retrieval-Augmented Generation. At question time the relevant passages are retrieved from a document collection and given to the language model as context, so the answer is based on them and the model weights do not change. Steps: chunking, embeddings, vector database, top-k retrieval, prompt with the passages, generation. This program does exactly that.

RAG versus fine-tuning: RAG gives knowledge at question time, suits knowledge that changes or has access restrictions, and can cite sources. Fine-tuning changes the model weights and suits behaviour or style.

What is an AI agent: a language model that uses tools in a loop. It requests a function call, the application checks permissions and runs it, the result goes back, and the model decides the next step. In a workflow the code fixes the steps. Limits belong in code, not in the prompt: least privilege, human approval for critical actions, audit log.

MCP versus DSP: the Model Context Protocol standardises how an AI application finds and calls tools. The Dataspace Protocol connects the connectors of two organisations with catalog, contract negotiation and transfer. An agent can use MCP to drive a connector.

Federated learning and federated RAG: in federated learning each party trains locally and a coordinator averages the weights (FedAvg), so raw data stays where it is. In federated RAG the query goes to the databases of several owners and each owner decides whether a search is permitted; nothing is centralised.

Data space and data sovereignty: a data space is an environment for trusted data sharing with agreed governance, policies and protocols. Data stays with its owner and only the rules are shared. The Dataspace Protocol defines catalog, contract negotiation and transfer. ODRL expresses policies. The Decentralized Claims Protocol handles identity with DIDs and verifiable credentials. The Eclipse Dataspace Components implement it with a control plane and a data plane.

Central versus decentralized identity: with Keycloak a central identity provider issues the tokens. In the Decentralized Claims Protocol every participant signs its own ID token and presents verifiable credentials, so there is no central party. Access control (who may call) can be enforced before delivery; usage control after delivery needs enforcement at the consumer, contracts and audits.

AI Spaces whitepaper: three patterns: collaborative model development with federated learning, inter-organizational inference with federated RAG, and cooperation of autonomous agents across organizations. Interoperability moves from the data layer to the interaction layer. Section 6.1 asks for next-generation connectors that let agents fetch data while reasoning and names MCP as an approach.

My prototype: with AI assistance I built a small agent that uses an MCP server to query an EDC connector for a supplier's stock level. The connector rejected a policy with a purpose constraint because no policy function was registered. I published the purpose as an asset property and checked it in the consumer code. The agent may only accept contracts for an approved purpose, everything else needs human approval. Open question: how an agent proves its mandate.

Information model versus data model: the information model describes meaning independent of technology (UML, standards such as the Asset Administration Shell). The data model implements it with tables, types, keys and constraints, or a JSON Schema. One information model can have several data models.
"""

# ---------------------------------------------------------------- 2. CHUNKING
chunks = [p.strip() for p in MY_INFO.split("\n\n") if p.strip()]


# ---------------------------------------------------------------- 3. VECTORS + VECTOR DATABASE
def embed(texts):
    """Ask the local embedding model to turn each text into a vector (a list of numbers)."""
    r = requests.post(f"{OLLAMA}/api/embed", json={"model": EMBED_MODEL, "input": texts}, timeout=120)
    r.raise_for_status()
    return r.json()["embeddings"]


try:
    vectors = embed(chunks)
except requests.exceptions.RequestException as error:
    raise SystemExit(f"Problem with Ollama: {str(error)[:150]}\nStart Ollama and run:\n  ollama pull {LLM}\n  ollama pull {EMBED_MODEL}")

db = chromadb.Client()                                  # in-memory vector database
collection = db.create_collection("about_me", metadata={"hnsw:space": "cosine"})
collection.add(ids=[f"chunk{i}" for i in range(len(chunks))], documents=chunks, embeddings=vectors)
print(f"{len(chunks)} chunks stored in Chroma. Ask me anything (empty line to quit).")

# ---------------------------------------------------------------- 4. ASK, RETRIEVE, ANSWER
while True:
    question = input("\nQuestion: ").strip()
    if not question:
        break

    # retrieve: embed the question, let Chroma find the 3 nearest chunks
    result = collection.query(query_embeddings=embed([question]), n_results=3)
    hits = result["documents"][0]
    for hit, distance in zip(hits, result["distances"][0]):
        print(f"  found [{1 - distance:.2f}] {hit[:90]}...")

    # generate: the small LLM answers only from those chunks
    messages = [
        {"role": "system", "content": "You answer questions about Sepehr Mortazavi using ONLY the context. "
                                      "If the answer is not in the context, say that you do not have that information. "
                                      "Answer in the language of the question, in at most four sentences."},
        {"role": "user", "content": "Context:\n" + "\n".join("- " + h for h in hits) + f"\n\nQuestion: {question}"},
    ]
    print("Answer: ", end="", flush=True)
    with requests.post(f"{OLLAMA}/api/chat", json={"model": LLM, "messages": messages, "stream": True},
                       stream=True, timeout=300) as response:
        response.raise_for_status()
        for line in response.iter_lines():
            if line:
                print(json.loads(line).get("message", {}).get("content", ""), end="", flush=True)
    print()
