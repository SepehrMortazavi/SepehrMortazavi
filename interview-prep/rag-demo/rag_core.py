"""Building blocks of the retrieval demo: chunking, embeddings, Chroma store, retrieval, prompts, Ollama client.

Pipeline (one line per stage, each is a function below):
    markdown files -> make_chunks -> Embedder.embed -> build_index (Chroma)        [ingest.py]
    question       -> Embedder.embed -> retrieve (top-k) -> prompt -> local LLM    [chat.py]
"""
from __future__ import annotations

import json
import math
import os
import re
import zlib
from collections import Counter
from dataclasses import dataclass
from pathlib import Path
from typing import Iterator, Optional

import requests

HERE = Path(__file__).parent
KNOWLEDGE_DIR = Path(os.environ.get("RAG_KNOWLEDGE_DIR", HERE / "knowledge"))
DB_DIR = Path(os.environ.get("RAG_DB_DIR", HERE / "chroma_db"))
COLLECTION = "interview_knowledge"

OLLAMA_URL = os.environ.get("OLLAMA_URL", "http://localhost:11434").rstrip("/")
LLM_MODEL = os.environ.get("OLLAMA_MODEL", "llama3.2:3b")
EMBED_MODEL = os.environ.get("OLLAMA_EMBED_MODEL", "nomic-embed-text")

CHUNK_CHARS = int(os.environ.get("RAG_CHUNK_CHARS", "900"))      # upper bound of one chunk
CHUNK_OVERLAP = int(os.environ.get("RAG_CHUNK_OVERLAP", "150"))  # characters carried into the next chunk


# --------------------------------------------------------------------------- chunking

@dataclass
class Chunk:
    id: str
    text: str       # heading + body, so the heading is part of what gets embedded
    source: str     # file name
    heading: str


def split_sections(markdown: str) -> list[tuple[str, str]]:
    """Split a markdown file into (heading, body) pairs at every '## ' heading."""
    sections: list[tuple[str, list[str]]] = []
    for line in markdown.splitlines():
        if line.startswith("## "):
            sections.append((line[3:].strip(), []))
        elif sections and not line.startswith("# "):
            sections[-1][1].append(line)
    return [(h, "\n".join(body).strip()) for h, body in sections if "".join(body).strip()]


def split_body(body: str, max_chars: int = CHUNK_CHARS, overlap: int = CHUNK_OVERLAP) -> list[str]:
    """Pack sentences into pieces of at most max_chars. The last sentences of a piece
    (up to `overlap` characters) are repeated at the start of the next one, so a fact that
    sits on a boundary stays complete in at least one piece."""
    if len(body) <= max_chars:
        return [body]
    sentences = re.split(r"(?<=[.!?])\s+", body)
    pieces: list[str] = []
    current: list[str] = []
    for sentence in sentences:
        if current and len(" ".join(current + [sentence])) > max_chars:
            pieces.append(" ".join(current))
            carry: list[str] = []
            for previous in reversed(current):
                if len(" ".join([previous] + carry)) > overlap:
                    break
                carry.insert(0, previous)
            current = carry
        current.append(sentence)
    if current:
        pieces.append(" ".join(current))
    return pieces


def make_chunks(directory: Path = KNOWLEDGE_DIR) -> list[Chunk]:
    chunks: list[Chunk] = []
    # knowledge/private/*.md is an optional overlay (git-ignored) for facts that should not be published
    for path in sorted(Path(directory).glob("*.md")) + sorted((Path(directory) / "private").glob("*.md")):
        for section_no, (heading, body) in enumerate(split_sections(path.read_text(encoding="utf-8"))):
            for piece_no, piece in enumerate(split_body(body)):
                chunks.append(Chunk(id=f"{path.stem}:{section_no}:{piece_no}", text=f"{heading}\n{piece}",
                                    source=path.name, heading=heading))
    return chunks


# --------------------------------------------------------------------------- embeddings

def _normalize(vector: list[float]) -> list[float]:
    norm = math.sqrt(sum(x * x for x in vector)) or 1.0
    return [x / norm for x in vector]


_STOPWORDS = set(
    "a an the of and or to in on at for with from by is are was were be been it this that these those as not no do "
    "does did you your i my me we our they their he she his her what which who how why when where can could would "
    "should have has had will may about into over under also than then there here so if but all any more most other "
    "some such only own same too very "
    "der die das den dem des ein eine einer eines einem einen und oder zu im am auf für mit von bei ist sind war waren "
    "sein wird werden haben hat hatte nicht kein keine ich sie wir ihr ihre mein meine was wer wie warum wann wo "
    "können kann auch als aus nach über unter zum zur wenn aber alle mehr nur sehr dass".split()
)


class LocalHashEmbedder:
    """Offline fallback: TF-IDF over hashed words and character trigrams, L2-normalised.
    It matches words, not meaning (unlike a neural embedding model), but needs no download.
    The IDF weights are fitted on the knowledge base during ingest and saved next to the database."""

    name = "local-hash"
    dim = 2048
    IDF_FILE = "local_idf.json"

    def __init__(self, idf: Optional[list[float]] = None):
        self.idf = idf or [1.0] * self.dim

    def _features(self, text: str) -> Counter:
        counts: Counter = Counter()
        for word in re.findall(r"[a-zäöüß0-9]+", text.lower()):
            if len(word) < 2 or word in _STOPWORDS:
                continue
            counts[zlib.crc32(("w:" + word).encode()) % self.dim] += 1.0
            if len(word) >= 5:
                for i in range(len(word) - 2):
                    counts[zlib.crc32(("t:" + word[i:i + 3]).encode()) % self.dim] += 0.3
        return counts

    def fit(self, texts: list[str]) -> None:
        document_frequency = [0] * self.dim
        for text in texts:
            for index in self._features(text):
                document_frequency[index] += 1
        n = len(texts)
        self.idf = [math.log((n + 1) / (df + 1)) + 1.0 for df in document_frequency]

    def save(self, directory: Path) -> None:
        (Path(directory) / self.IDF_FILE).write_text(json.dumps(self.idf))

    @classmethod
    def load(cls, directory: Path) -> "LocalHashEmbedder":
        path = Path(directory) / cls.IDF_FILE
        return cls(json.loads(path.read_text()) if path.exists() else None)

    def embed(self, texts: list[str]) -> list[list[float]]:
        vectors = []
        for text in texts:
            vector = [0.0] * self.dim
            for index, tf in self._features(text).items():
                vector[index] = (tf if tf < 1 else 1.0 + math.log(tf)) * self.idf[index]
            vectors.append(_normalize(vector))
        return vectors


class OllamaEmbedder:
    """Neural embeddings from a local Ollama server (default: nomic-embed-text)."""

    def __init__(self, model: str = EMBED_MODEL):
        self.model = model
        self.name = f"ollama:{model}"

    def embed(self, texts: list[str]) -> list[list[float]]:
        response = requests.post(f"{OLLAMA_URL}/api/embed", json={"model": self.model, "input": texts}, timeout=120)
        response.raise_for_status()
        return [_normalize(v) for v in response.json()["embeddings"]]


def ollama_models() -> Optional[set[str]]:
    """Names of the models the local Ollama server has, or None if it is not reachable."""
    try:
        response = requests.get(f"{OLLAMA_URL}/api/tags", timeout=1.5)
        response.raise_for_status()
        return {m["name"] for m in response.json().get("models", [])}
    except (requests.RequestException, ValueError):
        return None


def has_model(models: Optional[set[str]], name: str) -> bool:
    return bool(models) and (name in models or f"{name}:latest" in models)


def pick_embedder(preference: str = "auto"):
    """'local' -> hash embedder; 'ollama' -> Ollama or error; 'auto' -> Ollama if the model is there, else local."""
    if preference == "local":
        return LocalHashEmbedder()
    models = ollama_models()
    if has_model(models, EMBED_MODEL):
        return OllamaEmbedder()
    if preference == "ollama":
        raise RuntimeError(f"Ollama is not running or '{EMBED_MODEL}' is missing. Start Ollama and run: ollama pull {EMBED_MODEL}")
    return LocalHashEmbedder()


def embedder_from_name(name: str):
    if name == "local-hash":
        return LocalHashEmbedder.load(DB_DIR)
    if name.startswith("ollama:"):
        return OllamaEmbedder(name.split(":", 1)[1])
    raise ValueError(f"unknown embedder '{name}'")


# --------------------------------------------------------------------------- vector store (Chroma)

@dataclass
class Hit:
    rank: int
    id: str
    text: str
    source: str
    heading: str
    score: float    # cosine similarity, 1.0 = identical direction


def _client():
    import chromadb
    from chromadb.config import Settings
    DB_DIR.mkdir(parents=True, exist_ok=True)
    return chromadb.PersistentClient(path=str(DB_DIR), settings=Settings(anonymized_telemetry=False))


def build_index(chunks: list[Chunk], embedder) -> int:
    """(Re)build the Chroma collection from scratch. The embedder's name is stored with the collection,
    because queries must be embedded with the same model as the chunks."""
    client = _client()
    try:
        client.delete_collection(COLLECTION)
    except Exception:
        pass
    collection = client.create_collection(COLLECTION, metadata={"embedder": embedder.name, "hnsw:space": "cosine"})
    if hasattr(embedder, "fit"):                       # the offline embedder learns its word weights from the corpus
        embedder.fit([c.text for c in chunks])
        embedder.save(DB_DIR)
    vectors: list[list[float]] = []
    for start in range(0, len(chunks), 32):
        vectors += embedder.embed([c.text for c in chunks[start:start + 32]])
    collection.add(ids=[c.id for c in chunks], documents=[c.text for c in chunks], embeddings=vectors,
                   metadatas=[{"source": c.source, "heading": c.heading} for c in chunks])
    return collection.count()


class KnowledgeBase:
    """Opens the stored collection and answers nearest-neighbour queries."""

    def __init__(self):
        self.collection = _client().get_collection(COLLECTION)
        self.embedder = embedder_from_name((self.collection.metadata or {}).get("embedder", "local-hash"))
        self.size = self.collection.count()

    def retrieve(self, query: str, k: int = 4) -> list[Hit]:
        result = self.collection.query(query_embeddings=self.embedder.embed([query]), n_results=min(k, self.size),
                                       include=["documents", "metadatas", "distances"])
        hits = []
        for rank, (cid, text, meta, dist) in enumerate(zip(result["ids"][0], result["documents"][0],
                                                          result["metadatas"][0], result["distances"][0]), start=1):
            hits.append(Hit(rank, cid, text, meta["source"], meta["heading"], 1.0 - dist))
        return hits


# --------------------------------------------------------------------------- prompts

SYSTEM_RAG = (
    "You answer questions about the professional background of Sepehr Mortazavi for a job interview. "
    "Use ONLY the numbered context passages. If the answer is not in the passages, say briefly that this is not in "
    "the knowledge base; never guess and never invent facts. "
    "Answer in the language of the question (German, English or Persian). Be concise: at most five sentences. "
    "Cite the passages you used like [1] or [2]."
)

SYSTEM_AGENT = (
    "You answer questions about the professional background of Sepehr Mortazavi for a job interview. "
    "You have a tool search_knowledge(query) that searches his knowledge base. Call it with a short, specific query "
    "(you may call it again with a different query). Answer ONLY from the tool results; if they do not contain the "
    "answer, say briefly that this is not in the knowledge base. Answer in the language of the question, in at most "
    "five sentences, and cite passage numbers like [1]."
)

TOOLS = [{
    "type": "function",
    "function": {
        "name": "search_knowledge",
        "description": "Search the knowledge base (CV, projects, thesis, concepts). Returns numbered passages.",
        "parameters": {"type": "object", "properties": {"query": {"type": "string", "description": "what to look for"}},
                       "required": ["query"]},
    },
}]


def format_context(hits: list[Hit]) -> str:
    return "\n\n".join(f"[{h.rank}] {h.text}" for h in hits)


def rag_messages(question: str, hits: list[Hit]) -> list[dict]:
    return [{"role": "system", "content": SYSTEM_RAG},
            {"role": "user", "content": f"Context passages:\n\n{format_context(hits)}\n\nQuestion: {question}"}]


def extractive_answer(hits: list[Hit]) -> str:
    """Used when no language model is available: show the best passage instead of generating text."""
    return hits[0].text.split("\n", 1)[-1] if hits else "Nothing relevant found."


# --------------------------------------------------------------------------- Ollama chat client

OPTIONS = {"temperature": 0.1, "num_ctx": 4096}


def stream_chat(messages: list[dict], model: str = LLM_MODEL) -> Iterator[str]:
    """Yield the answer token by token (the HTTP response is newline-delimited JSON)."""
    with requests.post(f"{OLLAMA_URL}/api/chat", json={"model": model, "messages": messages, "stream": True,
                                                       "options": OPTIONS}, stream=True, timeout=300) as response:
        response.raise_for_status()
        for line in response.iter_lines():
            if line:
                piece = json.loads(line)
                if piece.get("message", {}).get("content"):
                    yield piece["message"]["content"]


def chat_once(messages: list[dict], model: str = LLM_MODEL, tools: Optional[list] = None) -> dict:
    body = {"model": model, "messages": messages, "stream": False, "options": OPTIONS}
    if tools:
        body["tools"] = tools
    response = requests.post(f"{OLLAMA_URL}/api/chat", json=body, timeout=300)
    response.raise_for_status()
    return response.json()["message"]


def agent_answer(question: str, kb: KnowledgeBase, k: int = 4, model: str = LLM_MODEL, max_steps: int = 3,
                 on_step=lambda text: None) -> tuple[str, list[Hit]]:
    """Agentic RAG: the model decides if and what to search. Loop: model asks for a tool call ->
    this code runs the search -> the result goes back to the model -> repeat until it answers."""
    messages = [{"role": "system", "content": SYSTEM_AGENT}, {"role": "user", "content": question}]
    seen: dict[str, Hit] = {}
    for _ in range(max_steps):
        message = chat_once(messages, model, tools=TOOLS)
        calls = message.get("tool_calls") or []
        if not calls:
            return message.get("content", ""), list(seen.values())
        messages.append(message)
        for call in calls:
            arguments = call["function"].get("arguments") or {}
            if isinstance(arguments, str):
                arguments = json.loads(arguments)
            query = arguments.get("query") or question
            hits = kb.retrieve(query, k)
            for hit in hits:
                seen.setdefault(hit.id, hit)
            on_step(f"tool call: search_knowledge({query!r}) -> {len(hits)} passages")
            messages.append({"role": "tool", "tool_name": call["function"]["name"], "content": format_context(hits)})
    messages.append({"role": "user", "content": "Answer now using only the passages above."})
    return chat_once(messages, model).get("content", ""), list(seen.values())
