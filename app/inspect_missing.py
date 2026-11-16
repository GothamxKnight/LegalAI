
from .chunking import extract_main_text, PDF_PATH
import re

pages = extract_main_text(PDF_PATH)

keywords = [
    "Electronic signature",
    "Delivery of services by service provider",
    "Audit of documents",
    "Sections 6, 7 and 8",
    "Validity of contracts formed",
]

for page in pages:
    lines = page["text"].splitlines()

    for i, line in enumerate(lines):
        if any(
            keyword.lower() in line.lower()
            for keyword in keywords
        ):
            print(f"\nPAGE {page['page_number']}")
            print("PREVIOUS:", lines[i - 1] if i > 0 else "")
            print("MATCH:", repr(line))
            print("NEXT:", lines[i + 1] if i + 1 < len(lines) else "")
