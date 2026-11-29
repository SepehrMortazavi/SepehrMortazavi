# Interview assistant: a small RAG demo (Chroma + local LLM)

A terminal chatbot that answers questions about one person's background. It does not ask a language
model from memory: it first **retrieves** the relevant passages from a small knowledge base stored in a
**Chroma vector database** and gives only those passages to a **local language model** (via Ollama).
That is Retrieval-Augmented Generation (RAG) in about 300 lines of Python.

It was built with the help of an AI coding assistant, to understand and show the RAG pipeline end to end.
The knowledge base contains only information that is already on the public portfolio and CV.

```
knowledge/*.md ──► chunking ──► embeddings ──► Chroma (vector DB, on disk)           python ingest.py
                   (by heading,   (Ollama                │
                    overlap for    nomic-embed-text      │ top-k nearest chunks (cosine similarity)
                    long ones)     or offline fallback)  ▼
question ──► embedding ──► retrieval ──► prompt: "answer ONLY from these passages" ──► local LLM ──► answer + sources
                                                                                      python chat.py
```

## Quick start

```bash
cd interview-prep/rag-demo
python3 -m venv .venv && source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt

# recommended: a local model server (https://ollama.com), models are downloaded once
ollama pull llama3.2:3b          # about 2 GB, answers the questions
ollama pull nomic-embed-text     # about 270 MB, turns text into vectors

python ingest.py                 # chunk the knowledge files, embed them, store them in Chroma
python chat.py                   # chat in the terminal
```

Without Ollama everything still runs: embeddings fall back to an offline TF-IDF vectoriser and the bot shows the
best passage instead of generating text. Smaller or larger models: `OLLAMA_MODEL=qwen2.5:3b python chat.py`.

Questions to try (German, English; the model answers in the language of the question):

```
What is your master's thesis about?
Haben Sie Erfahrung mit Kubernetes?
Do you know Java?                         <- the knowledge base is honest about gaps
Did you evaluate the segmentation quality? <- ... and about limitations
What is the difference between RAG and federated RAG?
Who is your favourite football player?     <- not in the knowledge base: the bot should say so
```

In the chat: `/context` shows the text of the retrieved chunks, `/agent` switches to agent mode, `/quit` ends.
One-shot: `python chat.py "Do you know Java?" --show-context`. Retrieval only: `python chat.py --no-llm`.

## What happens, step by step

| Stage | What | Where |
|---|---|---|
| Chunking | Every `##` section of a markdown file is one chunk (a question and its answer). Longer sections are cut at sentence boundaries into pieces of at most 900 characters, and the last sentences are repeated at the start of the next piece (overlap), so a fact on a boundary stays complete in one chunk. The heading is part of the chunk text. | `rag_core.make_chunks`, `split_body` |
| Embedding | Each chunk becomes a vector with `nomic-embed-text` (Ollama). Texts with similar meaning get nearby vectors. | `OllamaEmbedder` |
| Vector database | The vectors, the texts and the metadata (file, heading) are stored in a persistent Chroma collection with cosine distance. The collection remembers which embedder was used, because a question must be embedded with the same model. | `build_index` |
| Retrieval | The question is embedded and Chroma returns the k nearest chunks (default 4) with their similarity. | `KnowledgeBase.retrieve` |
| Prompt | The passages are numbered and put into the prompt. The system prompt says: use only these passages, say so if the answer is not there, cite numbers. | `rag_messages` |
| Generation | A small local model (3B parameters) answers and the answer is streamed token by token. Temperature is low (0.1). | `stream_chat` |
| Sources | The printed sources come from the retrieval step, not from the model, so the model cannot invent them. | `chat.show_retrieval` |

### Agent mode (agentic RAG)

`python chat.py --agent` gives the model a tool `search_knowledge(query)` instead of always retrieving once.
The model decides whether to search and with which query, the program runs the search and returns the result,
and this repeats (at most three times) until the model answers. It is the same tool-calling loop as in any
agent; the limit of what the agent may do lives in the code, not in the prompt. Small models are less reliable
at tool calling than at plain RAG, so agent mode is optional.

## Evaluation and tests

`python eval_retrieval.py` asks 38 test questions (German and English) and checks whether the expected chunk is
among the first k results (Recall@k, MRR). With the offline fallback embedder on the current knowledge base it
gives Recall@1 0.82, Recall@3 0.95, Recall@5 1.00. The question set is small and was written together with the
knowledge base, so this is a regression check, not a general benchmark. Run it again after switching to Ollama embeddings.

`pip install pytest && pytest` runs 11 tests against a fake Ollama server (chunking and overlap, retrieval,
streaming, the agent loop, fallback when Ollama is not running). They do not need a model.

## Limits

- The knowledge base is tiny (about 65 chunks), so retrieval is easy. A real system needs re-ranking, larger
  chunks of real documents, and evaluation of groundedness and not only of retrieval.
- A 3B model sometimes ignores instructions. The prompt asks it to refuse unknown questions; check the answer against the shown passages.
- The offline fallback matches words, not meaning. Persian questions work best with the language model, but retrieval
  is better in German or English because the knowledge base is written in those languages.
- There is no access control. In a data space (and in federated RAG) each owner would decide per request whether a
  passage may be used, **before** it enters the prompt.

## Files

| File | Purpose |
|---|---|
| `knowledge/*.md` | The knowledge base. Add a `## Question / Frage` section and run `python ingest.py` again. Files in `knowledge/private/` are loaded too but are git-ignored, for facts that should not be published. |
| `rag_core.py` | Chunking, embedders, Chroma store, retrieval, prompts, Ollama client, agent loop |
| `ingest.py` | Builds the index (`--show-chunks` prints every chunk, `--embedder local` forces the offline fallback) |
| `chat.py` | The terminal chatbot |
| `eval_retrieval.py` | Recall@k on test questions |
| `tests/` | Offline tests with a fake Ollama server |
| `sample_output.txt` | Real output of the retrieval stage with the offline embedder (no language model) |
