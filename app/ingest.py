
from pathlib import Path
import json
import fitz

ROOT = Path(__file__).resolve().parent.parent
RAW_DIR = ROOT / "data" / "raw"
PROCESSED_DIR = ROOT / "data" / "processed"


def extract_pdf(pdf_path):
    pages = []

    with fitz.open(pdf_path) as doc:
        for page_number, page in enumerate(doc, start=1):
            text = page.get_text("text")

            pages.append({
                "page_number": page_number,
                "text": text
            })

    return pages


def save_pages(pdf_path, pages):
    PROCESSED_DIR.mkdir(parents=True, exist_ok=True)

    output_path = PROCESSED_DIR / f"{pdf_path.stem}_pages.json"

    data = {
        "document_id": pdf_path.stem,
        "document_name": pdf_path.name,
        "document_type": "Act",
        "jurisdiction": "India",
        "year": 2000,
        "pages": pages
    }

    with open(output_path, "w", encoding="utf-8") as file:
        json.dump(data, file, indent=2, ensure_ascii=False)

    print(f"Saved: {output_path}")


if __name__ == "__main__":
    for pdf_path in RAW_DIR.glob("*.pdf"):
        pages = extract_pdf(pdf_path)

        total_chars = sum(len(p["text"]) for p in pages)

        print(f"Document: {pdf_path.name}")
        print(f"Pages: {len(pages)}")
        print(f"Characters: {total_chars}")

        save_pages(pdf_path, pages)
