
from app.chunking import (
    extract_main_text,
    PDF_PATH,
    SECTION_PATTERN
)

pages = extract_main_text(PDF_PATH)

for page in pages:
    if page["page_number"] not in [21, 22]:
        continue

    for line in page["text"].splitlines():
        if "52D." in line or "55." in line:
            print("\nPage:", page["page_number"])
            print("Text:", repr(line))
            print("Regex match:", bool(SECTION_PATTERN.match(line)))
