"""Federated retrieval for RAG (F-RAG) in its smallest form.

Three organizations keep their own documents and their own index. A question is sent to each of
them. Each one decides by its own policy whether to answer, and returns only its best passages.
The requester merges the passages and builds the prompt. No index and no document set is copied.

Run:  python frag_demo.py
"""
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


class Organization:
    """A data provider with a private document store, a private index and a policy."""

    def __init__(self, name, allowed_purposes, passages):
        self.name, self.allowed_purposes, self.passages = name, allowed_purposes, passages
        self.vectorizer = TfidfVectorizer().fit(passages)          # its own vector space
        self.index = self.vectorizer.transform(passages)

    def search(self, question, requester, purpose, k=2):
        if purpose not in self.allowed_purposes:                    # sovereignty: the owner decides
            return {"provider": self.name, "refused": f"purpose '{purpose}' not permitted"}
        scores = cosine_similarity(self.vectorizer.transform([question]), self.index)[0]
        best = sorted(zip(scores, self.passages), reverse=True)[:k]
        return {"provider": self.name,
                "passages": [{"text": p, "local_score": round(float(s), 3)} for s, p in best if s > 0]}


ORGS = [
    Organization("supplier-a", {"quality-analysis"}, [
        "Batch 4471 of brake disc BS-100 showed porosity in the casting and was blocked.",
        "The casting temperature for BS-100 was raised by 15 degrees in October 2026.",
        "Tool maintenance for the BS-200 line is planned for week 49."]),
    Organization("carmaker-b", {"quality-analysis", "production-planning"}, [
        "Field returns of brake disc BS-100 increased in vehicles built in September 2026.",
        "Returned BS-100 discs show cracks that start at pores near the friction surface.",
        "Production planning for model X requires 1,200 brake discs per week."]),
    Organization("test-lab-c", {"certification"}, [
        "Fatigue test report: BS-100 discs with casting porosity fail 30 percent earlier."]),
]


def federated_search(question, requester, purpose):
    answers = [org.search(question, requester, purpose) for org in ORGS]      # fan-out
    for a in answers:
        print(f"  {a['provider']:11}", "REFUSED: " + a["refused"] if "refused" in a else
              [(p["local_score"], p["text"][:48] + "...") for p in a["passages"]])
    passages = [{**p, "provider": a["provider"]} for a in answers if "passages" in a for p in a["passages"]]
    naive = sorted(passages, key=lambda p: -p["local_score"])
    # local scores come from different vector spaces, so the requester scores all passages again in one space
    common = TfidfVectorizer().fit([p["text"] for p in passages] + [question])
    for p in passages:
        p["common_score"] = round(float(cosine_similarity(
            common.transform([question]), common.transform([p["text"]]))[0][0]), 3)
    return naive, sorted(passages, key=lambda p: -p["common_score"])


if __name__ == "__main__":
    question = "Why do BS-100 brake discs crack and which batch has porosity?"
    print("question:", question, "\n\n1) answers of the providers (purpose = quality-analysis)")
    naive, reranked = federated_search(question, "did:web:carmaker-b.example", "quality-analysis")
    print("\n2) merged by the providers' own scores (not comparable across providers)")
    for p in naive:
        print(f"  {p['local_score']:.3f}  [{p['provider']}] {p['text'][:60]}...")
    print("\n3) re-ranked by the requester in one common vector space")
    for p in reranked:
        print(f"  {p['common_score']:.3f}  [{p['provider']}] {p['text'][:60]}...")
    print("\n4) prompt context with provenance")
    for p in reranked[:3]:
        print(f"  [{p['provider']}] {p['text']}")
