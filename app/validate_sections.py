
from pathlib import Path
from collections import Counter
import json
import re

ROOT = Path(__file__).resolve().parent.parent
PROCESSED = ROOT / "data" / "processed"

with open(PROCESSED / "it-act-2000_pages.json", encoding="utf-8") as f:
    document = json.load(f)

with open(PROCESSED / "it-act-2000_sections.json", encoding="utf-8") as f:
    sections = json.load(f)

# Extract section numbers from the Arrangement of Sections
toc_pattern = re.compile(r"^(\d+[A-Z]?)\.\s+\S")

expected = []

for page in document["pages"][:4]:
    for line in page["text"].splitlines():
        match = toc_pattern.match(line.strip())
        if match:
            expected.append(match.group(1))

actual = [s["section_number"] for s in sections]

expected_set = set(expected)
actual_set = set(actual)

missing = sorted(
    expected_set - actual_set,
    key=lambda x: (int(re.match(r"\d+", x).group()), x)
)

unexpected = sorted(
    actual_set - expected_set,
    key=lambda x: (int(re.match(r"\d+", x).group()), x)
)

duplicates = [
    number for number, count in Counter(actual).items()
    if count > 1
]

print("TOC entries:", len(expected))
print("Extracted sections:", len(actual))
print("Missing sections:", missing)
print("Unexpected sections:", unexpected)
print("Duplicate sections:", duplicates)

print("\nTarget section check:")
for number in ["3A", "6A", "7A", "9", "10A", "66", "66C"]:
    print(f"Section {number}: {'FOUND' if number in actual_set else 'MISSING'}")

import json

with open("data/processed/it-act-2000_sections.json") as f:
    sections = json.load(f)

for section in sections:
    if section["section_number"] in ["50", "52"]:
        print(
            section["section_number"],
            section["section_title"],
            section["status"]
        )