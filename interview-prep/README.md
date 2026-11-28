# Interview Prep: Software Engineer Datenökosysteme

Study notes, tested code examples and an adaptive quiz.

## Contents

| Folder | What |
|---|---|
| `quiz/` | **Data Ecosystems Drill**: a 4-option quiz in English. Wrong answers go to a Wrong bucket and come back until answered correctly; correct ones are mixed in for review. It has a Practice mode and an Exam mode, for each section and comprehensively. Open `quiz/index.html` in a browser. |
| `lessons/` | Lesson notes (Persian, with English/German terms) |
| `examples/sql` | PostgreSQL schema and constraint tests (all run on PostgreSQL 16) |
| `examples/python` | FastAPI inventory API, test client and Pydantic models |
| `examples/network` | Raw socket HTTP/HTTPS client and real tcpdump captures |

## Lessons so far

1. Data, information, information model vs. data model, serialization (`lessons/01-...`)
2. Protocols, TCP/IP, TLS, HTTP, APIs, REST (`lessons/02-...`)

Planned next: data spaces (sovereignty, Dataspace Protocol, EDC, identity, policies), then LLMs, agents, RAG, federated learning and federated RAG, and multi-agent systems.

## Updating the quiz

Add a section to `QUIZ_SECTIONS` and its questions to `QUIZ_QUESTIONS` in `quiz/questions.js`. `options[0]` is always the correct answer; the page shuffles them. The comprehensive scope includes every section automatically.
