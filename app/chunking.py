
from pathlib import Path
import fitz

ROOT = Path(__file__).resolve().parent.parent
PDF_PATH = ROOT / "data" / "raw" / "it-act-2000.pdf"


def extract_main_text(pdf_path):
    pages = []

    with fitz.open(pdf_path) as doc:

        for page_number, page in enumerate(doc, start=1):

            # Skip the arrangement of sections
            if page_number < 5:
                continue

            page_lines = []
            data = page.get_text("dict")

            for block in data["blocks"]:

                if "lines" not in block:
                    continue

                for line in block["lines"]:

                    text = "".join(
                        span["text"]
                        for span in line["spans"]
                    ).strip()

                    if not text:
                        continue

                    # Determine the dominant font size
                    spans = [
                        span for span in line["spans"]
                        if span["text"].strip()
                    ]

                    if not spans:
                        continue

                    font_size = max(
                        span["size"]
                        for span in spans
                    )

                    # Exclude smaller amendment footnotes
                    if font_size < 10:
                        continue

                    # Exclude isolated page numbers
                    if text.isdigit() and len(text) <= 3:
                        continue

                    page_lines.append(text)

            pages.append({
                "page_number": page_number,
                "text": "\n".join(page_lines)
            })

    return pages



import json
import re

OUTPUT_FILE = ROOT / "data" / "processed" / "it-act-2000_sections.json"

# Detect section headings using the .— separator
SECTION_PATTERN = re.compile(
    r"^(?:\d+\[)?(\d+[A-Z]?)\.\s+(.+?)\.\s*[—–-]\s*(.*)$"
)

OMITTED_PATTERN = re.compile(
    r"^(?:\d+\[)?(\d+[A-Z]?)\.\s+\[(.+?)\]\s+Omitted\b",
    re.IGNORECASE
)


CHAPTER_PATTERN = re.compile(
    r"^CHAPTER\s+([IVXLCDM]+|\d+)$",
    re.IGNORECASE
)


SECTION_START = re.compile(
    r"^(?:\d+\[)?\d+[A-Z]?\.\s+"
)


def detect_section(lines, i):
    line = lines[i]

    # First check whether this line is a complete heading
    match = SECTION_PATTERN.match(line)

    if match:
        return match, line, 1

    # Only combine lines if the first line
    # looks like the beginning of a section
    if not SECTION_START.match(line):
        return None, line, 1

    if i + 1 >= len(lines):
        return None, line, 1

    next_line = lines[i + 1]

    # Don't accidentally skip another section
    if SECTION_START.match(next_line):
        return None, line, 1

    combined = line + " " + next_line
    match = SECTION_PATTERN.match(combined)

    if match:
        return match, combined, 2

    return None, line, 1

def extract_sections(pages):
    sections = []
    current_section = None
    current_chapter = None

   
    for page in pages:
        page_number = page["page_number"]
        lines = [
            line.strip()
            for line in page["text"].splitlines()
            if line.strip()
        ]

        i = 0

        while i < len(lines):
            line = lines[i]

            chapter_match = CHAPTER_PATTERN.fullmatch(line)

            if chapter_match:
                current_chapter = line
                i += 1
                continue

            
            # First try a normal single-line heading
            section_match = SECTION_PATTERN.match(line)
            omitted_match = OMITTED_PATTERN.match(line)
            heading_text = line
            consumed = 1

            # Detect a possible section heading
            section_start_pattern = (
                r"^(?:\d+\[)?\d+[A-Z]?\.\s+"
            )

            if not section_match and not omitted_match:
                possible_start = re.match(
                    section_start_pattern,
                    line
                )

                if possible_start and i + 1 < len(lines):
                    next_line = lines[i + 1]

                    # Do not combine two separate sections
                    next_is_section = re.match(
                        section_start_pattern,
                        next_line
                    )

                    if not next_is_section:
                        combined = line + " " + next_line

                        match = SECTION_PATTERN.match(combined)

                        omitted_combined_match = OMITTED_PATTERN.match(combined)

                        if match:
                            section_match = match
                            heading_text = combined
                            consumed = 2

                        elif omitted_combined_match:
                            omitted_match = omitted_combined_match
                            heading_text = combined
                            consumed = 2
                        


            if section_match or omitted_match:
                if current_section is not None:
                    sections.append(current_section)

                
                match = section_match or omitted_match
                is_omitted = omitted_match is not None

                current_section = {
                    "document_id": "it-act-2000",
                    "section_number": match.group(1),
                    "section_title": match.group(2),
                    "chapter": current_chapter,
                    "status": "omitted" if is_omitted else "active",
                    "page_start": page_number,
                    "page_end": page_number,
                    "text": heading_text
                }


            elif current_section is not None:
                current_section["text"] += "\n" + line
                current_section["page_end"] = page_number

            i += consumed


    if current_section is not None:
        sections.append(current_section)

    return sections


if __name__ == "__main__":
    pages = extract_main_text(PDF_PATH)
    sections = extract_sections(pages)

    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)

    with open(OUTPUT_FILE, "w", encoding="utf-8") as file:
        json.dump(
            sections,
            file,
            indent=2,
            ensure_ascii=False
        )

    print("Total sections:", len(sections))

    print("\nFirst 10 sections:")
    for section in sections[:10]:
        print(
            f"Section {section['section_number']}: "
            f"{section['section_title']} "
            f"(Pages {section['page_start']}-{section['page_end']})"
        )

    numbers = [s["section_number"] for s in sections]
    duplicates = sorted({
        n for n in numbers if numbers.count(n) > 1
    })

    print("\nDuplicate section numbers:", duplicates)
