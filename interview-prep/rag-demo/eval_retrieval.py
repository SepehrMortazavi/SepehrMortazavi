"""Measure retrieval quality: for every test question, is the expected chunk among the top-k results?

    python eval_retrieval.py            # uses the index built by ingest.py
Recall@k = share of questions whose expected chunk is in the first k results; MRR = mean of 1/rank.
"""
from __future__ import annotations

from rag_core import KnowledgeBase

# (question, text that must appear in the heading of the right chunk)
TESTS = [
    ("What is your master's thesis about?", "master's thesis about"),
    ("Worum geht es in Ihrer Masterarbeit?", "master's thesis about"),
    ("How is the thesis system built?", "Architektur"),
    ("Wie deployen Sie die Anwendung?", "How do you deploy it"),
    ("Why did you separate the model service?", "split the model service"),
    ("Haben Sie die Segmentierung evaluiert?", "evaluate the segmentation"),
    ("What was your biggest technical challenge?", "hardest technical problem"),
    ("Which security measures did you take?", "security"),
    ("Did you use AI agents for development?", "AI agents in the thesis"),
    ("Do you know Java?", "know Java"),
    ("Haben Sie Erfahrung mit EDC oder Datenräumen?", "data spaces or EDC"),
    ("Have you worked with LLM agents?", "LLM agents"),
    ("Have you contributed to open source?", "open source"),
    ("Which languages do you speak?", "languages do you speak"),
    ("Was machen Sie aktuell beruflich?", "current job"),
    ("Do you have experience with Kubernetes?", "Kubernetes, Helm and Docker"),
    ("Erfahrung mit CI/CD?", "CI/CD and DevOps"),
    ("How do you test your software?", "test and ensure software quality"),
    ("Tell me about the 3D-print management system", "3D-print management"),
    ("What did you do in robotics?", "robotics and reinforcement"),
    ("Have you built something that runs in production?", "production"),
    ("What is RAG?", "What is RAG"),
    ("Why do you split documents into chunks?", "chunking"),
    ("What is an AI agent?", "What is an AI agent"),
    ("What is the difference between RAG and federated RAG?", "federated RAG"),
    ("How does MCP differ from DSP?", "MCP"),
    ("What is data sovereignty?", "data space and what is data sovereignty"),
    ("What does the Dataspace Protocol define?", "Dataspace Protocol define"),
    ("Can a policy guarantee how data is used?", "guarantee how data is used"),
    ("What does the AI Spaces whitepaper say?", "AI Spaces whitepaper"),
    ("What did your prototype with the agent show?", "agent prototype"),
    ("What is the difference between an information model and a data model?", "information model and a data model"),
]


def main() -> None:
    kb = KnowledgeBase()
    ks = (1, 3, 5)
    hits_at = {k: 0 for k in ks}
    reciprocal = 0.0
    misses = []
    for question, expected in TESTS:
        results = kb.retrieve(question, max(ks))
        rank = next((h.rank for h in results if expected.lower() in h.heading.lower()), None)
        for k in ks:
            hits_at[k] += bool(rank and rank <= k)
        reciprocal += 1 / rank if rank else 0
        if not rank or rank > 1:
            misses.append((question, rank, results[0].heading))
    n = len(TESTS)
    print(f"embedder {kb.embedder.name} | {kb.size} chunks | {n} questions")
    print("  ".join(f"Recall@{k} = {hits_at[k] / n:.2f}" for k in ks) + f"  MRR = {reciprocal / n:.2f}")
    for question, rank, first in misses:
        print(f"  not first: {question!r} -> expected chunk at rank {rank}; first result: {first}")


if __name__ == "__main__":
    main()
