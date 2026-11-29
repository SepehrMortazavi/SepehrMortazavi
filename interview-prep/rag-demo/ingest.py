"""Chunk the knowledge files, embed the chunks and store them in a Chroma vector database.

    python ingest.py                      # embedder: Ollama if available, otherwise offline fallback
    python ingest.py --embedder local     # force the offline fallback
    python ingest.py --show-chunks        # print every chunk
"""
from __future__ import annotations

import argparse
from collections import Counter

from rag_core import CHUNK_CHARS, CHUNK_OVERLAP, DB_DIR, KNOWLEDGE_DIR, build_index, make_chunks, pick_embedder


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--embedder", choices=["auto", "local", "ollama"], default="auto")
    parser.add_argument("--show-chunks", action="store_true")
    args = parser.parse_args()

    chunks = make_chunks()
    if not chunks:
        raise SystemExit(f"No markdown files with '## ' sections found in {KNOWLEDGE_DIR}")
    embedder = pick_embedder(args.embedder)
    per_file = Counter(c.source for c in chunks)
    sizes = [len(c.text) for c in chunks]
    print(f"{len(chunks)} chunks from {len(per_file)} files "
          f"(max {CHUNK_CHARS} characters, overlap {CHUNK_OVERLAP}; sizes {min(sizes)}-{max(sizes)}, mean {sum(sizes) // len(sizes)})")
    for name, count in sorted(per_file.items()):
        print(f"  {name:<14} {count:>3} chunks")
    if args.show_chunks:
        for chunk in chunks:
            print(f"\n--- {chunk.id}  ({len(chunk.text)} chars)\n{chunk.text}")
    print(f"embedder: {embedder.name}")
    count = build_index(chunks, embedder)
    print(f"stored {count} vectors in Chroma at {DB_DIR}")


if __name__ == "__main__":
    main()
