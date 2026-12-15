# Databricks notebook source
# /// script
# [tool.databricks.environment]
# environment_version = "6"
# ///
# MAGIC %md
# MAGIC # 03 - Visual Extraction
# MAGIC
# MAGIC Identify pages with limited extracted text and save page images for inspection.

# COMMAND ----------

# MAGIC %pip install pymupdf
# MAGIC dbutils.library.restartPython()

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

# Use the same processed directory as Notebook 02.
PROCESSED_DIR = Path(
    "/Volumes/jumbo_intelligence/knowledge/raw/processed"
)

OUTPUT_DIR = PROCESSED_DIR / "visuals"
PAGE_DATA = PROCESSED_DIR / "jumbo_pages.jsonl"

# Create the output directory using Databricks utilities.
dbutils.fs.mkdirs(str(OUTPUT_DIR))

# Validate input files.
if not PDF_PATH.is_file():
    raise FileNotFoundError(f"Source PDF not found: {PDF_PATH}")

if not PAGE_DATA.is_file():
    raise FileNotFoundError(
        f"Extracted page data not found: {PAGE_DATA}. "
        "Run Notebook 02 first."
    )

print("PDF:", PDF_PATH)
print("Page data:", PAGE_DATA)
print("Visual output:", OUTPUT_DIR)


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


def render_pages(pdf_path, page_numbers, output_dir, dpi=150):
    """Render selected PDF pages as PNG images."""

    import pymupdf

    output_dir = Path(output_dir)
    dbutils.fs.mkdirs(str(output_dir))

    rendered_files = []

    with pymupdf.open(pdf_path) as document:
        for page_number in page_numbers:

            if page_number < 1 or page_number > len(document):
                print(f"Skipping invalid page: {page_number}")
                continue

            page = document[page_number - 1]

            pixmap = page.get_pixmap(
                dpi=dpi,
                alpha=False
            )

            output_file = (
                output_dir / f"page_{page_number:03d}.png"
            )

            pixmap.save(str(output_file))
            rendered_files.append(output_file)

    return rendered_files


# COMMAND ----------

page_records = load_jsonl(PAGE_DATA)
visual_pages = identify_visual_pages(page_records)

# Extract page numbers from the flagged records.
visual_page_numbers = [
    record["page"] for record in visual_pages
]

if EXTRACTION["render_pages_for_visual_review"]:
    image_files = render_pages(
        PDF_PATH,
        visual_page_numbers,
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

# COMMAND ----------


