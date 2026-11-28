"""Retrieval-Augmented Generation (RAG) in its smallest complete form.

Pipeline: documents -> chunks -> vectors -> index -> retrieve (after permission filter)
          -> prompt with sources -> generation.

The vectors here are TF-IDF vectors (word statistics). Production systems use a neural
embedding model instead, which also matches paraphrases; the pipeline is the same.

Run:  python rag_demo.py            (retrieval + prompt)
      python rag_demo.py --generate (also asks a model through the `claude` CLI)
"""
import subprocess
import sys

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

DOCUMENTS = [
    {"id": "spec-BS-100", "allowed_roles": {"engineer", "buyer"}, "text":
        "The front brake disc BS-100 has a diameter of 312 mm and a minimum thickness of 22 mm. "
        "It is made of grey cast iron GG-20. The disc must be replaced when the thickness falls "
        "below the minimum thickness. The recommended tightening torque for the wheel bolts is 120 Nm."},
    {"id": "quality-report-2026-10", "allowed_roles": {"engineer"}, "text":
        "In October 2026 the reject rate of brake disc BS-100 rose to 3.1 percent. The main cause "
        "was porosity in the casting of batch 4471. Batch 4471 was blocked and must not be shipped. "
        "Corrective action: the casting temperature was raised by 15 degrees."},
    {"id": "price-agreement", "allowed_roles": {"buyer"}, "text":
        "The agreed unit price for brake disc BS-100 is 38.50 EUR for orders above 500 pieces. "
        "The price is confidential and valid until 31 December 2026. Delivery time is 10 working days."},
]


def chunk(text, size=28, overlap=8):
    """Split into overlapping word windows so a fact cut at a boundary survives in one chunk."""
    words = text.split()
    step = size - overlap
    return [" ".join(words[i:i + size]) for i in range(0, max(len(words) - overlap, 1), step)]


CHUNKS = [{"doc": d["id"], "allowed_roles": d["allowed_roles"], "text": c}
          for d in DOCUMENTS for c in chunk(d["text"])]
vectorizer = TfidfVectorizer()
INDEX = vectorizer.fit_transform([c["text"] for c in CHUNKS])      # the "vector store"


def retrieve(question, role, k=2):
    allowed = [i for i, c in enumerate(CHUNKS) if role in c["allowed_roles"]]   # filter BEFORE ranking
    scores = cosine_similarity(vectorizer.transform([question]), INDEX[allowed])[0]
    ranked = sorted(zip(scores, allowed), reverse=True)[:k]
    return [(round(float(s), 3), CHUNKS[i]) for s, i in ranked if s > 0]


def build_prompt(question, hits):
    sources = "\n".join(f"[{c['doc']}] {c['text']}" for _, c in hits)
    return ("Answer the question using only the sources below. Cite the source id in brackets. "
            "If the sources do not contain the answer, say that you do not know.\n\n"
            f"Sources:\n{sources}\n\nQuestion: {question}")


if __name__ == "__main__":
    print(f"{len(DOCUMENTS)} documents -> {len(CHUNKS)} chunks, vocabulary of {len(vectorizer.vocabulary_)} terms\n")
    question = "Why did the reject rate of BS-100 go up and which batch is affected?"
    for role in ("engineer", "buyer"):
        hits = retrieve(question, role)
        print(f"--- role = {role}")
        for score, c in hits:
            print(f"  score {score}  [{c['doc']}] {c['text'][:70]}...")
        prompt = build_prompt(question, hits)
        if "--generate" in sys.argv:
            out = subprocess.run(["claude", "-p", prompt, "--tools", ""], capture_output=True, text=True, timeout=180)
            print("  ANSWER:", out.stdout.strip())
        print()
    print("=== prompt sent to the model for role = engineer ===")
    print(build_prompt(question, retrieve(question, "engineer")))
