
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PROCESSED = ROOT / "data" / "processed"

INPUT_FILE = PROCESSED / "it-act-2000_sections.json"
OUTPUT_FILE = PROCESSED / "it-act-2000_chunks.json"

MAX_CHARS = 1500
TARGET_CHARS = 1200


def split_text(text):
    """Split long text while preserving paragraph boundaries."""

    if len(text) <= MAX_CHARS:
        return [text]

    # Split at line boundaries first
    lines = text.splitlines()
    chunks = []
    current = ""

    for line in lines:
        line = line.strip()

        if not line:
            continue

        candidate = current + "\n" + line if current else line

        if len(candidate) <= TARGET_CHARS:
            current = candidate
        else:
            if current:
                chunks.append(current)

            current = line

    if current:
        chunks.append(current)

    # Handle unusually long individual lines
    final_chunks = []

    for chunk in chunks:
        if len(chunk) <= MAX_CHARS:
            final_chunks.append(chunk)
        else:
            # Last-resort split for long lines
            for i in range(0, len(chunk), TARGET_CHARS):
                final_chunks.append(chunk[i:i + TARGET_CHARS])

    return final_chunks


def create_chunks(sections):
    chunks = []

    for section in sections:
        number = section["section_number"]
        status = section.get("status", "unknown")

        parts = (
            [section["text"]]
            if status == "omitted"
            else split_text(section["text"])
        )

        for index, part in enumerate(parts, start=1):
            chunk = {
                "chunk_id": (
                    f"it-act-2000-sec-{number}-{index:03d}"
                ),
                "document_id": section["document_id"],
                "section_number": number,
                "section_title": section["section_title"],
                "chapter": section["chapter"],
                "status": status,
                "page_start": section["page_start"],
                "page_end": section["page_end"],
                "chunk_index": index,
                "text": part
            }

            chunks.append(chunk)

    return chunks


def main():
    with open(INPUT_FILE, encoding="utf-8") as f:
        sections = json.load(f)

    chunks = create_chunks(sections)

    with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
        json.dump(chunks, f, indent=2, ensure_ascii=False)

    print("Total sections:", len(sections))
    print("Total chunks:", len(chunks))
    print("Chunks saved to:", OUTPUT_FILE)

    print("\nFirst 5 chunks:")
    for chunk in chunks[:5]:
        print(
            chunk["chunk_id"],
            "|",
            len(chunk["text"]),
            "characters"
        )


if __name__ == "__main__":
    main()
