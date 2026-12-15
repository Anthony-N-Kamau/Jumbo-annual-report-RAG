# Databricks notebook source
# MAGIC %md
# MAGIC # 04 - Chunking and Metadata
# MAGIC Split extracted report text into overlapping chunks with page references.

# COMMAND ----------

from pathlib import Path
import json

INPUT_FILE = Path(
    "/Volumes/jumbo_intelligence/knowledge/processed/jumbo_pages.jsonl"
)
OUTPUT_FILE = Path(
    "/Volumes/jumbo_intelligence/knowledge/processed/jumbo_chunks.jsonl"
)

CHUNK_SIZE = 1200
CHUNK_OVERLAP = 200

# COMMAND ----------

def load_jsonl(path):
    """Load JSON Lines records."""

    with path.open(encoding="utf-8") as file:
        return [json.loads(line) for line in file if line.strip()]

# COMMAND ----------

def split_text(text, chunk_size=CHUNK_SIZE, overlap=CHUNK_OVERLAP):
    """Split text into character-based chunks with overlap."""

    if chunk_size <= 0 or overlap < 0 or overlap >= chunk_size:
        raise ValueError("Require chunk_size > overlap >= 0.")

    chunks = []
    start = 0

    while start < len(text):
        end = min(start + chunk_size, len(text))
        chunk = text[start:end].strip()

        if chunk:
            chunks.append(chunk)

        if end == len(text):
            break

        start = end - overlap

    return chunks

# COMMAND ----------

def build_chunks(pages):
    """Create chunks and preserve their source page metadata."""

    records = []

    for page in pages:
        for chunk_number, text in enumerate(split_text(page["text"])):
            records.append({
                "chunk_id": f"page_{page['page']}_chunk_{chunk_number}",
                "text": text,
                "page": page["page"],
                "source": page["source"],
                "language": page.get("language", "nl"),
            })

    return records

# COMMAND ----------

def save_jsonl(records, path):
    """Write records to a JSON Lines file."""

    path.parent.mkdir(parents=True, exist_ok=True)

    with path.open("w", encoding="utf-8") as file:
        for record in records:
            file.write(json.dumps(record, ensure_ascii=False) + "\n")

# COMMAND ----------

pages = load_jsonl(INPUT_FILE)
chunks = build_chunks(pages)
save_jsonl(chunks, OUTPUT_FILE)

print(f"Pages processed: {len(pages)}")
print(f"Chunks created: {len(chunks)}")
print(f"Output: {OUTPUT_FILE}")

# COMMAND ----------

# Inspect one chunk and its source reference.
if chunks:
    print(chunks[0])
