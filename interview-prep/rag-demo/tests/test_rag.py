"""Tests for the retrieval demo. A fake Ollama server (below) stands in for the real one,
so the tests run offline and need no model."""
from __future__ import annotations

import json
import threading
from http.server import BaseHTTPRequestHandler, HTTPServer

import pytest

import chat
import eval_retrieval
import rag_core
from rag_core import LocalHashEmbedder, OllamaEmbedder

SEEN: list[dict] = []     # chat requests received by the fake server


class FakeOllama(BaseHTTPRequestHandler):
    def log_message(self, *args):
        pass

    def _send(self, payload, lines=False):
        data = ("\n".join(json.dumps(p) for p in payload) + "\n" if lines else json.dumps(payload)).encode()
        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def do_GET(self):
        self._send({"models": [{"name": "llama3.2:3b"}, {"name": "nomic-embed-text:latest"}]})

    def do_POST(self):
        body = json.loads(self.rfile.read(int(self.headers["Content-Length"])))
        if self.path == "/api/embed":
            self._send({"embeddings": LocalHashEmbedder().embed(body["input"])})
            return
        SEEN.append(body)
        called_tool = any(m["role"] == "tool" for m in body["messages"])
        if body.get("tools") and not called_tool:
            self._send({"message": {"role": "assistant", "content": "", "tool_calls": [
                {"function": {"name": "search_knowledge", "arguments": {"query": "java experience"}}}]}})
        elif body.get("stream"):
            self._send([{"message": {"content": "Python is my focus "}, "done": False},
                        {"message": {"content": "[1]"}, "done": False}, {"done": True}], lines=True)
        else:
            self._send({"message": {"role": "assistant", "content": "No Java yet [1]."}})


@pytest.fixture()
def fake_ollama(monkeypatch):
    server = HTTPServer(("127.0.0.1", 0), FakeOllama)
    threading.Thread(target=server.serve_forever, daemon=True).start()
    monkeypatch.setattr(rag_core, "OLLAMA_URL", f"http://127.0.0.1:{server.server_port}")
    SEEN.clear()
    yield
    server.shutdown()


@pytest.fixture()
def local_index(tmp_path, monkeypatch):
    monkeypatch.setattr(rag_core, "DB_DIR", tmp_path / "db")
    rag_core.build_index(rag_core.make_chunks(), LocalHashEmbedder())
    return rag_core.KnowledgeBase()


# --------------------------------------------------------------------------- chunking

def test_split_sections_ignores_title_and_empty_sections():
    sections = rag_core.split_sections("# Title\n\n## A\ntext a\n\n## Empty\n\n## B\ntext b\nmore\n")
    assert sections == [("A", "text a"), ("B", "text b\nmore")]


def test_long_text_is_split_with_overlap():
    sentences = [f"Sentence number {i} says something useful." for i in range(30)]
    pieces = rag_core.split_body(" ".join(sentences), max_chars=200, overlap=60)
    assert len(pieces) > 3
    assert all(len(p) <= 200 for p in pieces)
    for first, second in zip(pieces, pieces[1:]):
        assert first.split(". ")[-1].rstrip(".") in second          # the last sentence is repeated
    assert all(s in " ".join(pieces) for s in sentences)           # nothing is lost


def test_knowledge_base_chunks_are_unique_and_bounded():
    chunks = rag_core.make_chunks()
    assert 40 < len(chunks) < 120
    assert len({c.id for c in chunks}) == len(chunks)
    assert all(c.heading and len(c.text) <= rag_core.CHUNK_CHARS + len(c.heading) + 1 for c in chunks)


# --------------------------------------------------------------------------- retrieval

def test_local_embedder_is_deterministic_and_normalised():
    embedder = LocalHashEmbedder()
    a, b = embedder.embed(["Kubernetes deployment"]), embedder.embed(["Kubernetes deployment"])
    assert a == b
    assert abs(sum(x * x for x in a[0]) - 1.0) < 1e-9


def test_retrieval_finds_the_right_chunk(local_index):
    hits = local_index.retrieve("Do you know Java?", 3)
    assert "Java" in hits[0].heading
    assert hits[0].source == "gaps.md"
    assert [h.rank for h in hits] == [1, 2, 3]
    assert hits[0].score >= hits[1].score


def test_retrieval_quality_on_test_questions(local_index):
    headings = {c.heading.lower() for c in rag_core.make_chunks()}
    tests = [(q, e) for q, e in eval_retrieval.TESTS if any(e.lower() in h for h in headings)]
    assert len(tests) >= 35
    found = sum(any(e.lower() in h.heading.lower() for h in local_index.retrieve(q, 3)) for q, e in tests)
    assert found / len(tests) >= 0.9


def test_embedder_name_is_stored_with_the_collection(local_index):
    assert local_index.embedder.name == "local-hash"


# --------------------------------------------------------------------------- Ollama paths (fake server)

def test_index_with_ollama_embeddings(fake_ollama, tmp_path, monkeypatch):
    monkeypatch.setattr(rag_core, "DB_DIR", tmp_path / "db")
    assert isinstance(rag_core.pick_embedder("auto"), OllamaEmbedder)
    rag_core.build_index(rag_core.make_chunks(), rag_core.pick_embedder("auto"))
    kb = rag_core.KnowledgeBase()
    assert kb.embedder.name == "ollama:nomic-embed-text"
    assert "Java" in kb.retrieve("Do you know Java?", 3)[0].heading


def test_rag_answer_streams_and_prompt_contains_the_context(fake_ollama, local_index, capsys):
    chat.answer_rag(local_index, "Do you know Java?", 3, "llama3.2:3b", use_llm=True, show_text=False)
    out = capsys.readouterr().out
    assert "Python is my focus [1]" in out
    prompt = SEEN[-1]["messages"]
    assert "ONLY the numbered context passages" in prompt[0]["content"]
    assert "no Java project experience" in prompt[1]["content"] and "Question: Do you know Java?" in prompt[1]["content"]


def test_agent_loop_calls_the_search_tool_then_answers(fake_ollama, local_index):
    steps = []
    text, hits = rag_core.agent_answer("Do you know Java?", local_index, k=3, on_step=steps.append)
    assert text == "No Java yet [1]."
    assert steps and "search_knowledge('java experience')" in steps[0]
    assert hits and "Java" in hits[0].heading
    assert any(m["role"] == "tool" for m in SEEN[-1]["messages"])


def test_without_ollama_the_demo_falls_back_to_the_best_passage(local_index, monkeypatch, capsys):
    monkeypatch.setattr(rag_core, "OLLAMA_URL", "http://127.0.0.1:9")      # nothing listens here
    assert rag_core.ollama_models() is None
    assert isinstance(rag_core.pick_embedder("auto"), LocalHashEmbedder)
    chat.answer_rag(local_index, "Do you know Java?", 3, "llama3.2:3b", use_llm=True, show_text=False)
    out = capsys.readouterr().out
    assert "language model failed" in out and "no Java project experience" in out
