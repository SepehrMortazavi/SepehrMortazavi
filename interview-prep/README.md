# Interview Prep: Software Engineer Datenökosysteme

Study notes, tested code examples and a comprehensive exam with 174 questions.

## Practise

| How | Where | What you get |
|---|---|---|
| Read on GitHub | [`quiz/exam/`](quiz/exam/README.md) | One exam per section and a [comprehensive exam](quiz/exam/comprehensive.md). Answers and explanations open with "Show answer". Works in the browser and in the GitHub mobile app. |
| Interactive, offline | [`quiz/exam.html`](quiz/exam.html) | Download the file and open it in any browser. Practice mode repeats wrong answers until you get them right. Exam mode asks 20, 50 or all questions once and scores each section. Progress is kept in that browser. |

Sections: the role and the AI Spaces paper, data and information models, data models in practice (SQL),
networks and protocols, HTTP/APIs/REST, data spaces (DSP, DCP, ODRL, EDC), EDC in practice, and LLMs/agents/MCP/RAG.

## Contents

| Folder | What |
|---|---|
| `quiz/` | Question bank (`questions.js`), the page (`index.html`), the generator (`build.js`) and the generated exams |
| `lessons/` | Lesson notes (Persian, with English/German terms) |
| `examples/sql` | PostgreSQL schema and constraint tests (run on PostgreSQL 16) |
| `examples/python` | FastAPI inventory API, test client and Pydantic models |
| `examples/network` | Raw socket HTTP/HTTPS client and real tcpdump captures |
| `examples/dataspace` | Mini dataspace: a Python simulation of the DSP flow with identity and policies |
| `examples/edc-real-run` | Outputs of a real run of the Eclipse EDC samples |
| `examples/agent` | MCP server that exposes a connector to an AI agent, a real agent run, and a RAG demo |

## Updating the exam

Edit `quiz/questions.js` (`options[0]` is always the correct answer), then run `node build.js` in `quiz/`.
It regenerates `exam.html` and everything in `quiz/exam/`.
