# Databricks notebook source
# /// script
# [tool.databricks.environment]
# environment_version = "6"
# ///
# MAGIC %md
# MAGIC # 04 - Chunking and Metadata
# MAGIC Split extracted report text into overlapping chunks with page references.

# COMMAND ----------

from pathlib import Path
import json


PROCESSED_DIR = Path(
    "/Volumes/jumbo_intelligence/knowledge/raw/processed"
)

INPUT_FILE = PROCESSED_DIR / "jumbo_pages.jsonl"

OUTPUT_FILE = PROCESSED_DIR / "jumbo_chunks.jsonl"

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

# COMMAND ----------


# Search for relevant passages, excluding the table of contents.
search_terms = [
    "commerciële strategie",
    "totaalomzet",
    "nettoresultaat",
    "duurzaamheidsstrategie",
    "energie en emissies",
    "verpakkingsmateriaal",
    "voedselverspilling",
    "due diligence",
    "medewerkerstevredenheid",
    "risicomanagement"
]

for term in search_terms:
    matches = [
        chunk for chunk in chunks
        if chunk.get("page", 0) > 2
        and term.lower() in chunk.get("text", "").lower()
        and "inhoudsopgave" not in chunk.get("text", "").lower()[:100]
    ]

    print(f"\n{'=' * 65}")
    print(f"TOPIC: {term} | MATCHES: {len(matches)}")

    for chunk in matches[:3]:
        print(f"\nChunk ID: {chunk['chunk_id']}")
        print(f"PDF page: {chunk['page']}")
        print(f"Text:\n{chunk['text'][:1000]}")

