# Experience by technology

## Do you have experience with Kubernetes, Helm and Docker? / Erfahrung mit Kubernetes, Helm und Docker?
Yes, from my master's thesis and my work at Ostfalia. The thesis platform runs locally with Docker Compose and on a Kubernetes cluster (MicroK8s with GPU) deployed with a Helm chart, with ingress, TLS, a Secret for the database password and a PersistentVolumeClaim for PostgreSQL. At Ostfalia I deploy AI and software components on Linux servers. Church OS runs in Docker behind Nginx. (Ja, Docker, Kubernetes und Helm habe ich in der Masterarbeit praktisch eingesetzt.)

## Do you have experience with CI/CD and DevOps? / Erfahrung mit CI/CD und DevOps?
Yes. The thesis project has a GitLab CI pipeline with test, build, deploy and verify stages: unit tests first, images built with Kaniko, deployment with helm upgrade --install, and a final check of pods, logs and health. Images are tagged by content hash so unchanged model code is not pulled again. At Ostfalia I maintain Linux servers, documentation and project structures in GitLab. (CI/CD mit GitLab CI, Deployment mit Helm.)

## Do you have experience with Python, FastAPI and REST APIs? / Erfahrung mit Python, FastAPI und REST?
Python is my main language. I built REST APIs with FastAPI (thesis: model service with health, parameters, segment, auth and history endpoints, input validation with 422 responses, API key header) and web applications with Django (3D-print manager, robot control app). I know status codes such as 200, 401, 403, 404, 409 and 422 and the difference between authentication and authorization. (Python, FastAPI, Django, REST-Schnittstellen.)

## Do you have experience with databases and data models? / Erfahrung mit Datenbanken und Datenmodellen?
PostgreSQL in the thesis (users and projects tables, bcrypt password hashes), the 3D-print manager and Church OS. I know data types (NUMERIC for money, TIMESTAMPTZ for time), keys, constraints (NOT NULL, UNIQUE, CHECK, foreign keys) and the difference between an information model and a data model. SQL is good, not expert level. (PostgreSQL, SQL, Datenmodellierung.)

## How do you test and ensure software quality? / Wie testen Sie, wie sichern Sie Qualität?
The thesis has 31 unit tests with a stubbed model for the API logic and integration tests against the running stack, run in the GitLab CI pipeline before every build. Dependencies are pinned for reproducible builds, uploads are validated, and a health check gates deployment. For model quality I only did visual inspection, which I state as a limitation. (Unit-Tests, Integrationstests, Qualitätssicherung, CI-Pipeline.)

## Do you have experience with Linux and servers? / Erfahrung mit Linux und Servern?
Yes. At Ostfalia I set up and maintain the Linux-based lab and server infrastructure and deploy AI components on GDPR-compliant servers. I work with Ubuntu, Git and GitLab daily. (Linux-Server, DSGVO-konformes Deployment.)

## Do you have experience with machine learning and computer vision? / Erfahrung mit maschinellem Lernen und Computer Vision?
Deep learning for image segmentation (Cellpose in the thesis, using a pretrained model), satellite change detection with OpenCV and GDAL, reinforcement learning for a robot arm in simulation, and imitation learning with a robot control app. PyTorch and NumPy are familiar. I used pretrained models and have not trained large models from scratch. (Deep Learning, Bildsegmentierung, Reinforcement Learning.)

## Do you have experience with git and collaboration? / Erfahrung mit Git und Zusammenarbeit?
Git and GitLab every day, with project structures and documentation in GitLab at Ostfalia, merge-based group projects (3D-print manager) and a changelog discipline in the thesis project. I supervise bachelor groups, which means explaining design decisions and reviewing their work. (Git, GitLab, Teamarbeit, Betreuung.)

## Do you know microservices and software architecture? / Microservices und Softwarearchitektur?
The thesis system is a small service-based architecture with three services and a clear API contract between them, and I compared monolith and microservice styles there. I document decisions and know arc42, C4 and architecture decision records from my preparation. I choose boundaries by resource needs: a GPU model service is separated from a lightweight application. (Softwarearchitektur, Microservices, Dienstgrenzen.)
