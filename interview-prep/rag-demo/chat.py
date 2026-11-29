"""Terminal chatbot: answers questions about the candidate with RAG (Chroma + local LLM via Ollama).

    python chat.py                         # interactive
    python chat.py "Do you know Java?"     # one question
    python chat.py --agent                 # agentic RAG: the model decides when and what to search
    python chat.py --no-llm                # retrieval only (no language model needed)

In the chat:  /agent  /context  /help  /quit
"""
from __future__ import annotations

import argparse
import sys

import requests

from rag_core import LLM_MODEL, Hit, KnowledgeBase, agent_answer, extractive_answer, has_model, ollama_models, rag_messages, stream_chat

COLOR = sys.stdout.isatty()
EXAMPLES = ["What is your master's thesis about?", "Do you know Java?", "Haben Sie Erfahrung mit Kubernetes?",
            "What is the difference between RAG and federated RAG?", "Who is your favourite football player?"]


def style(code: str, text: str) -> str:
    return f"\033[{code}m{text}\033[0m" if COLOR else text


def show_retrieval(hits: list[Hit], kb: KnowledgeBase, show_text: bool) -> None:
    print(style("2", f"retrieval: top {len(hits)} of {kb.size} chunks, cosine similarity, embedder {kb.embedder.name}"))
    for hit in hits:
        print(style("2", f"  [{hit.rank}] {hit.score:5.2f}  {hit.source} > {hit.heading}"))
        if show_text:
            print(style("2", "      " + hit.text.split("\n", 1)[-1][:300].replace("\n", " ") + "..."))


def answer_rag(kb: KnowledgeBase, question: str, k: int, model: str, use_llm: bool, show_text: bool) -> None:
    hits = kb.retrieve(question, k)
    show_retrieval(hits, kb, show_text)
    if use_llm:
        try:
            print(style("1", "answer: "), end="", flush=True)
            for piece in stream_chat(rag_messages(question, hits), model):
                print(piece, end="", flush=True)
            print()
            return
        except requests.RequestException as error:
            print(f"\n(language model failed: {error}; showing the best passage instead)")
    print(style("1", f"best passage (similarity {hits[0].score:.2f}): ") + extractive_answer(hits))


def answer_agent(kb: KnowledgeBase, question: str, k: int, model: str, show_text: bool) -> None:
    try:
        text, hits = agent_answer(question, kb, k, model, on_step=lambda step: print(style("2", "  " + step)))
    except requests.RequestException as error:
        print(f"(agent mode failed: {error}; try without --agent)")
        return
    if hits:
        print(style("2", "passages the agent saw: " + ", ".join(f"{h.source} > {h.heading}" for h in hits)))
    print(style("1", "answer: ") + text)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("question", nargs="?")
    parser.add_argument("--agent", action="store_true", help="agentic RAG with a search tool")
    parser.add_argument("--k", type=int, default=4, help="passages to retrieve")
    parser.add_argument("--model", default=LLM_MODEL)
    parser.add_argument("--no-llm", action="store_true", help="retrieval only")
    parser.add_argument("--show-context", action="store_true", help="print the text of retrieved chunks")
    args = parser.parse_args()

    try:
        kb = KnowledgeBase()
    except Exception:
        raise SystemExit("No index found. Run first:  python ingest.py")

    llm_ready = not args.no_llm and has_model(ollama_models(), args.model)
    if not args.no_llm and not llm_ready:
        print(f"Language model '{args.model}' not available (start Ollama and run: ollama pull {args.model}). "
              "Falling back to showing the best passage.\n")
    agent = args.agent and llm_ready
    show_text = args.show_context

    def ask(question: str) -> None:
        print()
        if agent:
            answer_agent(kb, question, args.k, args.model, show_text)
        else:
            answer_rag(kb, question, args.k, args.model, llm_ready, show_text)
        print()

    if args.question:
        ask(args.question)
        return

    mode = "agentic RAG" if agent else "RAG"
    print(style("1", f"Interview assistant ({mode})") + f"  |  {kb.size} chunks in Chroma  |  embedder {kb.embedder.name}  |  "
          f"LLM {args.model if llm_ready else 'none (retrieval only)'}")
    print("Ask about the candidate in German, English or Persian. Try:\n  " + "\n  ".join(EXAMPLES))
    print("Commands: /agent  /context  /help  /quit\n")
    while True:
        try:
            question = input(style("36", "ask> ")).strip()
        except (EOFError, KeyboardInterrupt):
            print()
            return
        if not question:
            continue
        if question in ("/quit", "/exit", "/q"):
            return
        if question == "/help":
            print(__doc__)
        elif question == "/context":
            show_text = not show_text
            print(f"showing chunk text: {show_text}")
        elif question == "/agent":
            if llm_ready:
                agent = not agent
                print(f"agent mode: {agent}")
            else:
                print("agent mode needs a language model")
        else:
            ask(question)


if __name__ == "__main__":
    main()
