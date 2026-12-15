# Databricks notebook source
# /// script
# [tool.databricks.environment]
# environment_version = "6"
# ///
# MAGIC %md
# MAGIC # 05 - Embedding and Indexing
# MAGIC Generate multilingual embeddings and persist vectors with chunk metadata.
# MAGIC The embedding model is shared across both generation-model experiments.

# COMMAND ----------

# MAGIC %pip install sentence-transformers
# MAGIC dbutils.library.restartPython()

# COMMAND ----------

from pathlib import Path
import json
import numpy as np

PROCESSED_DIR = Path(
    "/Volumes/jumbo_intelligence/knowledge/raw/processed"
)

INPUT_FILE = PROCESSED_DIR / "jumbo_chunks.jsonl"
OUTPUT_DIR = PROCESSED_DIR / "index"

MODEL_NAME = "sentence-transformers/paraphrase-multilingual-mpnet-base-v2"

# COMMAND ----------

def load_jsonl(path):
    """Load JSON Lines records."""

    with path.open(encoding="utf-8") as file:
        return [json.loads(line) for line in file if line.strip()]

# COMMAND ----------

def create_embeddings(texts, model_name=MODEL_NAME):
    """Encode text using a multilingual sentence-transformer."""

    try:
        from sentence_transformers import SentenceTransformer
    except ImportError as exc:
        raise ImportError(
            "Install sentence-transformers before running this notebook."
        ) from exc

    model = SentenceTransformer(model_name)
    vectors = model.encode(
        texts,
        batch_size=32,
        show_progress_bar=True,
        convert_to_numpy=True,
        normalize_embeddings=True,
    )

    return vectors.astype("float32")

# COMMAND ----------

chunks = load_jsonl(INPUT_FILE)

if not chunks:
    raise ValueError("No chunks found. Run Notebook 04 first.")

texts = [record["text"] for record in chunks]
vectors = create_embeddings(texts)

# COMMAND ----------

def save_index(records, vectors, output_dir):
    """Save vectors and their matching metadata."""

    output_dir.mkdir(parents=True, exist_ok=True)
    np.save(output_dir / "embeddings.npy", vectors)

    metadata_path = output_dir / "chunks.jsonl"
    with metadata_path.open("w", encoding="utf-8") as file:
        for record in records:
            file.write(json.dumps(record, ensure_ascii=False) + "\n")

save_index(chunks, vectors, OUTPUT_DIR)

print(f"Embeddings created: {vectors.shape[0]}")
print(f"Embedding dimensions: {vectors.shape[1]}")
print(f"Index files saved in: {OUTPUT_DIR}")
