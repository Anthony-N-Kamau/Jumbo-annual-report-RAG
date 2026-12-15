# Databricks notebook source
# MAGIC %md
# MAGIC # 03 - Visual Extraction
# MAGIC
# MAGIC Identify pages with limited extracted text and save page images for inspection.

# COMMAND ----------

from pathlib import Path
import sys
import json

# Locate the project root.
PROJECT_ROOT = next(
    (
        path
        for path in [Path.cwd(), *Path.cwd().parents]
        if (path / "configs/ingestion.yaml").exists()
        and (path / "src/config.py").exists()
    ),
    None,
)

if PROJECT_ROOT is None:
    raise FileNotFoundError("Could not locate the project root.")

sys.path.insert(0, str(PROJECT_ROOT))

from src.config import load_config

# Load ingestion settings.
CONFIG = load_config(PROJECT_ROOT / "configs/ingestion.yaml")

PDF_PATH = Path(CONFIG["source"]["pdf_path"])
EXTRACTION = CONFIG["extraction"]

OUTPUT_DIR = Path(
    "/Volumes/jumbo_intelligence/knowledge/processed/visuals"
)

PAGE_DATA = Path(
    "/Volumes/jumbo_intelligence/knowledge/processed/jumbo_pages.jsonl"
)

if not PDF_PATH.is_file():
    raise FileNotFoundError(f"Source PDF not found: {PDF_PATH}")

if not PAGE_DATA.is_file():
    raise FileNotFoundError(
        f"Extracted page data not found: {PAGE_DATA}. "
        "Run Notebook 02 first."
    )

# COMMAND ----------

def load_jsonl(path):
    """Load JSON Lines records."""

    with path.open(encoding="utf-8") as file:
        return [json.loads(line) for line in file if line.strip()]


# COMMAND ----------

def identify_visual_pages(records, text_threshold=250):
    """Flag pages with little extracted text for visual review."""

    return [
        record for record in records
        if len(record.get("text", "")) < text_threshold
    ]


# COMMAND ----------

def render_pages(pdf_path, records, output_dir, dpi=120):
    """Render selected PDF pages as PNG images."""

    import fitz

    output_dir.mkdir(parents=True, exist_ok=True)
    saved_files = []

    with fitz.open(pdf_path) as document:
        for record in records:
            page_index = record["page"] - 1

            if not 0 <= page_index < len(document):
                raise ValueError(
                    f"Invalid page number: {record['page']}"
                )

            page = document.load_page(page_index)

            pixmap = page.get_pixmap(
                dpi=dpi,
                colorspace=fitz.csRGB,
                alpha=False,
            )

            image_path = (
                output_dir / f"page_{record['page']:03d}.png"
            )

            pixmap.save(image_path)
            saved_files.append(str(image_path))

    return saved_files


# COMMAND ----------

page_records = load_jsonl(PAGE_DATA)
visual_pages = identify_visual_pages(page_records)

if EXTRACTION["render_pages_for_visual_review"]:
    image_files = render_pages(
        PDF_PATH,
        visual_pages,
        OUTPUT_DIR,
    )
else:
    image_files = []

print(f"Pages flagged for visual review: {len(visual_pages)}")
print(f"Page images saved: {len(image_files)}")
print(f"Image directory: {OUTPUT_DIR}")


# COMMAND ----------

def run_ocr(image_path, language="nld+eng"):
    """Extract text from an image using Tesseract OCR."""

    import pytesseract
    from PIL import Image

    return pytesseract.image_to_string(
        Image.open(image_path),
        lang=language,
    )


# COMMAND ----------

# OCR remains optional and follows the ingestion configuration.
if EXTRACTION["ocr_enabled"]:
    if image_files:
        print("OCR is enabled. Tesseract must be installed.")
    else:
        print("OCR is enabled, but no page images are available.")
else:
    print("OCR is disabled in ingestion.yaml.")
