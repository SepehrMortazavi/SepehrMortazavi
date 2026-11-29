# Master's thesis: cell segmentation platform

## What is your master's thesis about? / Worum geht es in Ihrer Masterarbeit?
A browser-based platform for cell segmentation with Cellpose. Users upload microscopy images, adjust parameters and download the masks. The point is data protection: the images never leave the lab network, so it is a GDPR-compliant (DSGVO-konforme) on-premise alternative to cloud-hosted tools such as the public Cellpose demo on HuggingFace. My contribution is the architecture, deployment and operation, not a new model: I did not train Cellpose myself.

## How is the thesis system built? / Wie ist die Architektur?
Three independent services in one internal network: an app container (Gradio and FastAPI, the only service users reach), a model container (FastAPI and Cellpose, internal only, also handles user accounts and job history) and a PostgreSQL 16 database. The services talk over HTTP and REST. Users log in with bcrypt-hashed passwords; admins see all history, normal users only their own.

## What exactly did you build on Kubernetes? / Was genau haben Sie auf Kubernetes gebaut?
The thesis platform is a Helm chart for a MicroK8s cluster with a GPU node. Three Deployments (app, model, PostgreSQL), ClusterIP Services so only the app is reachable from outside through an Ingress (ingress class public, TLS from a cert-manager ClusterIssuer, body size 55 MB and 900 second timeouts for long inference), a PersistentVolumeClaim and a Secret for the database, an init container that waits for the database, and startup, readiness and liveness probes (the model gets about five minutes to load its weights before liveness starts). The model pod asks for one nvidia.com/gpu, tolerates the GPU taint and has memory requests and limits. Values like image tags and the password are passed with --set-string; the pipeline uses helm upgrade --install --wait with a timeout. (Helm-Chart, Probes, GPU-Scheduling, Secrets, PVC.)

## Tell me about a Kubernetes problem you debugged / Ein Kubernetes-Problem, das Sie gelöst haben
My first memory limit for the model pod was far too high. The pod stayed Pending because no node could satisfy it, and Helm then failed with a timeout (client rate limiter Wait returned context deadline exceeded), which looks like a Helm problem and is really a scheduling problem. I set a realistic 16 GiB limit that fits Cellpose, PyTorch and some buffer, and documented the reason in the values file. (Pod Pending, Helm-Timeout, Ressourcenlimits.)

## How do you deploy it? / Wie deployen Sie?
Locally with Docker Compose on CPU. On the server with Kubernetes (MicroK8s with the GPU add-on) and a Helm chart, with an nginx ingress and TLS from cert-manager. A GitLab CI pipeline runs four stages: test, build (images built with Kaniko), deploy (helm upgrade --install) and verify (pod status, logs and a live health check). The runner is tagged for a node with an NVIDIA A40 GPU.

## Why did you split the model service from the application? / Warum getrennt?
The model service needs a GPU, loads weights at start-up and its image is about 6.8 GB, while the application is lightweight. Separated, they can be deployed and scaled independently and the model can be exchanged without changing the API contract. I tag the model image with a hash of its source files, so Kubernetes does not pull the 6.8 GB image again when the model code did not change. It is the same idea as control plane and data plane in the Eclipse Dataspace Components.

## How did you test the thesis system? / Wie haben Sie getestet?
31 unit tests that run with a stubbed Cellpose, so they test the API logic (validation, status codes) and not the model. Integration tests run against the running stack. Upload validation checks file extension and MIME type, a 50 MB limit and a maximum resolution, and answers 422 for invalid files.

## Did you evaluate the segmentation quality? / Haben Sie die Segmentierungsqualität evaluiert?
No, and the thesis says so plainly. Segmentation results were assessed by visual inspection only. I did not compare against ground truth and did not compute IoU, average precision or Dice. Timing numbers are indicative observations from manual runs on an A40 GPU, not a controlled benchmark, and the external feedback came from one person. A benchmark with a fixed image set, repeated runs and statistics is listed as future work.

## What was the hardest technical problem? / Größte technische Herausforderung?
The PostgreSQL pod in Kubernetes lost its data on restart. I added a PersistentVolumeClaim. Then a rolling update got stuck, because a ReadWriteOnce volume cannot be mounted by the old and the new pod at the same time, so I set the deployment strategy to Recreate. Result: data survives restarts. The remaining limitation is a single database pod without replication or backup, which the thesis states as a limitation.

## What did you do for security? / Sicherheit?
Passwords are hashed with bcrypt. The database password is a Kubernetes Secret filled from a protected GitLab variable and is not stored in the values file. The app sends security headers (nosniff, frame deny, referrer policy), error messages are generic instead of leaking internals, and file names are sanitised in logs.

## How do you limit GPU load? / Gleichzeitige Anfragen?
An asyncio semaphore with one slot is designed to serialise inference, so concurrent requests queue instead of competing for GPU memory. This behaviour was designed but not measured and not covered by the automated tests.

## Did you use AI agents in the thesis project? / KI-Agenten in der Masterarbeit?
Yes, as a developer. The repository contains role-based coding agents for development, DevOps, Kubernetes, documentation and debugging with fixed conventions and hand-offs between them, and an instruction file that enforces the architecture, forbids changes to the API contract and requires a changelog entry for every change. I used these tools to work faster and I reviewed and tested the results myself.
