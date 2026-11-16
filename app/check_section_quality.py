
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FILE = ROOT / "data/processed/it-act-2000_sections.json"

with open(FILE, encoding="utf-8") as f:
    sections = json.load(f)

print("Total sections:", len(sections))

# Check for duplicate numbers
numbers = [s["section_number"] for s in sections]
print("Unique sections:", len(set(numbers)))

# Inspect selected sections
targets = ["20", "49", "50", "52", "52D", "55", "66", "66C", "94"]

for section in sections:
    if section["section_number"] in targets:
        print("\n" + "=" * 50)
        print("Section:", section["section_number"])
        print("Title:", section["section_title"])
        print("Status:", section.get("status", "unknown"))
        print("Pages:", section["page_start"], "-", section["page_end"])
        print("Text length:", len(section["text"]))
        print("Text preview:")
        print(section["text"][:350])
        print("END PREVIEW:")
        print(section["text"][-150:])
