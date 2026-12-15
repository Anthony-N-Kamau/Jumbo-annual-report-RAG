# Databricks notebook source
# /// script
# [tool.databricks.environment]
# environment_version = "6"
# ///
# MAGIC %md
# MAGIC # 02 - Document Ingestion
# MAGIC
# MAGIC Extract page-level text from the Jumbo annual report.

# COMMAND ----------

# MAGIC %pip install pymupdf pyyaml
# MAGIC dbutils.library.restartPython()

# COMMAND ----------

PROCESSED_DIR = (
    "/Volumes/jumbo_intelligence/knowledge/raw/processed"
)

dbutils.fs.mkdirs(PROCESSED_DIR)

print("Processed directory created:", PROCESSED_DIR)

# COMMAND ----------

from pathlib import Path
import sys
import json

# Locate the project root from the current working directory.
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

# Load document ingestion settings.
CONFIG = load_config(PROJECT_ROOT / "configs/ingestion.yaml")

PDF_PATH = Path(CONFIG["source"]["pdf_path"])

OUTPUT_DIR = Path(
    "/Volumes/jumbo_intelligence/knowledge/raw/processed"
)

OUTPUT_FILE = OUTPUT_DIR / "jumbo_pages.jsonl"

# Check that the source PDF exists.
if not PDF_PATH.is_file():
    raise FileNotFoundError(f"Source PDF not found: {PDF_PATH}")

# COMMAND ----------

def extract_pages(pdf_path):
    """Extract text and page metadata using PyMuPDF."""

    try:
        import pymupdf
    except ImportError as exc:
        raise ImportError(
            "Install PyMuPDF (pymupdf) before running this notebook."
        ) from exc

    pages = []

    with pymupdf.open(pdf_path) as document:
        for page_number, page in enumerate(document, start=1):
            pages.append({
                "page": page_number,
                "text": page.get_text("text").strip(),
                "source": pdf_path.name,
                "language": "nl",
            })

    return pages


# COMMAND ----------

def save_jsonl(records, output_path):
    """Save records as one JSON object per line."""

    output_path.parent.mkdir(parents=True, exist_ok=True)

    with output_path.open("w", encoding="utf-8") as file:
        for record in records:
            file.write(json.dumps(record, ensure_ascii=False) + "\n")


# COMMAND ----------

pages = extract_pages(PDF_PATH)
save_jsonl(pages, OUTPUT_FILE)

print(f"Pages extracted: {len(pages)}")
print(f"Pages containing text: {sum(bool(p['text']) for p in pages)}")
print(f"Output: {OUTPUT_FILE}")

# COMMAND ----------

# Preview the first extracted page.
print(pages[0]["text"][:1500] if pages else "No pages extracted.")
