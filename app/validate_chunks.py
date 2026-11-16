
import json
from pathlib import Path
from collections import defaultdict

ROOT = Path(__file__).resolve().parent.parent
PROCESSED = ROOT / "data" / "processed"

with open(PROCESSED / "it-act-2000_sections.json", encoding="utf-8") as f:
    sections = json.load(f)

with open(PROCESSED / "it-act-2000_chunks.json", encoding="utf-8") as f:
    chunks = json.load(f)

grouped = defaultdict(list)

for chunk in chunks:
    grouped[chunk["section_number"]].append(chunk)

print("Total sections:", len(sections))
print("Total chunks:", len(chunks))

print("\nChecking text integrity...")

failed = []

for section in sections:
    number = section["section_number"]
    parts = sorted(
        grouped[number],
        key=lambda x: x["chunk_index"]
    )

    original = section["text"]
    reconstructed = "\n".join(
        chunk["text"] for chunk in parts
    )

    # Ignore whitespace differences caused by splitting
    normalize = lambda text: "".join(text.split())

    if normalize(original) != normalize(reconstructed):
        failed.append(number)

print("Sections with text mismatch:", failed)

print("\nChecking chunk sizes...")

oversized = [
    (c["chunk_id"], len(c["text"]))
    for c in chunks
    if len(c["text"]) > 1500
]

print("Chunks over 1500 characters:", oversized)

print("\nChecking chunk IDs...")

ids = [c["chunk_id"] for c in chunks]

print("Unique chunk IDs:", len(set(ids)))
print("Duplicate chunk IDs:", len(ids) - len(set(ids)))

print("\nChecking section coverage...")

missing = [
    s["section_number"]
    for s in sections
    if s["section_number"] not in grouped
]

print("Sections without chunks:", missing)
