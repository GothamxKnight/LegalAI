
import json
from pathlib import Path
from statistics import median

ROOT = Path(__file__).resolve().parent.parent
FILE = ROOT / "data/processed/it-act-2000_sections.json"

with open(FILE, encoding="utf-8") as f:
    sections = json.load(f)

active = [
    s for s in sections
    if s.get("status") != "omitted"
]

lengths = [len(s["text"]) for s in active]

print("Total sections:", len(sections))
print("Substantive sections:", len(active))
print("Omitted sections:", len(sections) - len(active))

print("\nSection lengths (characters)")
print("Minimum:", min(lengths))
print("Median:", median(lengths))
print("Maximum:", max(lengths))

print("\nSections longer than 2000 characters:")
for section in active:
    if len(section["text"]) > 2000:
        print(
            f"Section {section['section_number']}: "
            f"{len(section['text'])} characters"
        )
