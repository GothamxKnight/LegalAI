
from pathlib import Path
import json
import re

ROOT = Path(__file__).resolve().parent.parent
FILE = ROOT / "data" / "processed" / "it-act-2000_pages.json"

missing = [
    "20", "49", "50", "51", "52", "52A",
    "52B", "52D", "53", "55", "56",
    "91", "92", "93", "94"
]

with open(FILE, encoding="utf-8") as f:
    document = json.load(f)

# Search the actual Act, not the table of contents.
for number in missing:
    pattern = re.compile(
        rf"(?<!\w){re.escape(number)}\.\s*",
        re.IGNORECASE
    )

    print(f"\n{'=' * 40}")
    print(f"SECTION {number}")
    print("=" * 40)

    found = False

    for page in document["pages"][4:]:
        lines = page["text"].splitlines()

        for i, line in enumerate(lines):
            if pattern.search(line):
                found = True

                print(f"Page {page['page_number']}")
                print("PREVIOUS:", lines[i - 1].strip() if i else "")
                print("MATCH:", line.strip())
                print(
                    "NEXT:",
                    lines[i + 1].strip()
                    if i + 1 < len(lines) else ""
                )

    if not found:
        print("No matching numbered line found.")
