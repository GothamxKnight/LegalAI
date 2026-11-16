
from pathlib import Path
import fitz

ROOT = Path(__file__).resolve().parent.parent
PDF_PATH = ROOT / "data" / "raw" / "it-act-2000.pdf"

with fitz.open(PDF_PATH) as doc:
    page = doc[4]

    data = page.get_text("dict")

    for block in data["blocks"]:
        if "lines" not in block:
            continue

        for line in block["lines"]:
            y0 = line["bbox"][1]

            # Inspect bottom portion of page
            if y0 < 690:
                continue

            text = "".join(
                span["text"]
                for span in line["spans"]
            )

            font_sizes = [
                round(span["size"], 1)
                for span in line["spans"]
            ]

            print(
                f"Y={y0:.1f} | "
                f"Font={font_sizes} | "
                f"Text={text}"
            )
