# Interview Prep: Software Engineer Datenökosysteme

A study booklet, an exam with 215 questions, and the code that was really executed for both.

## 1. Read: the booklet (جزوه)

| How | Where |
|---|---|
| PDF, 83 pages | [`jozveh/Jozveh-Data-Ecosystems.pdf`](jozveh/Jozveh-Data-Ecosystems.pdf) |
| On GitHub | [`jozveh/README.md`](jozveh/README.md) |
| One HTML file, offline | [`jozveh/jozveh.html`](jozveh/jozveh.html) (download and open in a browser) |

The booklet is written in Persian with the English and German terms in parentheses. Every concept follows the
same order: definition, explanation, kinds, relation to the job.

| Part | Content |
|---|---|
| 0 | The job ad (five tasks, requirements) and the map of all concepts in five layers |
| 1 | Data and meaning: data, information, metadata, information model, data model, schema, formats, interoperability |
| 2 | Communication: protocols, TCP/IP, TLS, HTTP, APIs, REST, authentication and authorization |
| 3 | Trust between organizations: data ecosystems, data sovereignty, data spaces, DSP, DCP, ODRL, EDC |
| 4 | AI in one organization: LLMs, tool calling, agents, MCP, RAG, and a real agent run on EDC |
| 5 | AI across organizations (AI Spaces): federated learning, F-RAG, multi-agent systems, next-generation connectors |
| 6 | Engineering and research practice: architecture, testing, containers, cloud, CI/CD, open source, standards |
| 7 | The final case: one project from problem statement to publication, mapped to the five tasks of the job ad |
| Appendix | FA/EN/DE glossary, key sentences of the ad, what was really executed, exam map, sources |

## 2. Practise: the exam

| How | Where | What you get |
|---|---|---|
| Read on GitHub | [`quiz/exam/`](quiz/exam/README.md) | One exam per section and a [comprehensive exam](quiz/exam/comprehensive.md). Answers and explanations open with "Show answer". Works in the browser and in the GitHub mobile app. |
| Interactive, offline | [`quiz/exam.html`](quiz/exam.html) | Download the file and open it in any browser. Practice mode repeats wrong answers until you get them right. Exam mode asks 20, 50 or all questions once and scores each section. Progress is kept in that browser. |

Every question names the booklet section that explains its answer (`Booklet section: 3.5.2`), and all
questions were checked against the booklet text.

Ten sections: the role and the AI Spaces paper, data and information models, data models in practice (SQL),
networks and protocols, HTTP/APIs/REST, data spaces (DSP, DCP, ODRL, EDC), EDC in practice, LLMs/agents/MCP/RAG,
federated AI and AI Spaces, and engineering, research and the final case.

## 3. Run: the examples

| Folder | What |
|---|---|
| `examples/sql` | PostgreSQL schema and constraint tests (run on PostgreSQL 16) |
| `examples/python` | FastAPI inventory API, test client and Pydantic models |
| `examples/network` | Raw socket HTTP/HTTPS client and real tcpdump captures |
| `examples/dataspace` | Mini dataspace: a Python simulation of the DSP flow with identity and policies |
| `examples/edc-real-run` | Outputs of a real run of the Eclipse EDC samples |
| `examples/edc-agent` | Python client for the EDC Management API, an MCP server on top of it, and a real agent run with a mandate check and an audit log |
| `examples/agent` | MCP server on the simulated dataspace, raw MCP messages, and a RAG demo |
| `examples/federated` | Federated averaging, federated retrieval with per-owner policies, and a proposal-response negotiation |
| `simple-rag` | **Start here for the demo.** One file (`rag.py`): my information is chunked, stored in Chroma, and a small local model (Ollama) answers questions from the retrieved chunks. |
| `rag-demo` | A small RAG chatbot in the terminal: knowledge files are chunked and stored in Chroma, a local model (Ollama) answers from the retrieved passages, with an agent mode and a retrieval evaluation. Start with its README. |

Other folders: `lessons/` (earlier lesson notes, superseded by the booklet) and `quiz/` (question bank
`questions.js`, the page `index.html`, the generator `build.js`, and the generated exams).

## Updating

- Exam: edit `quiz/questions.js` (`options[0]` is always the correct answer), then run `node build.js` in `quiz/`.
- Booklet: edit `jozveh/src/*.md`, then run `python build.py <folder with the Vazirmatn .woff2 files>` and
  `node make_pdf.js` in `jozveh/` (needs the Python packages `markdown` and `beautifulsoup4`, and Playwright).
