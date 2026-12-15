# Databricks notebook source
# /// script
# [tool.databricks.environment]
# environment_version = "6"
# ///
# MAGIC %md
# MAGIC # 06 - RAG Pipeline
# MAGIC Retrieve relevant report chunks and generate an answer grounded in them.
# MAGIC Configure an OpenAI-compatible endpoint and credentials before generation.

# COMMAND ----------

# MAGIC %pip install -U mlflow
# MAGIC %pip install sentence-transformers
# MAGIC dbutils.library.restartPython()

# COMMAND ----------

from pathlib import Path
import json
import os
import numpy as np

# Load the index from the processed directory.
PROCESSED_DIR = Path(
    "/Volumes/jumbo_intelligence/knowledge/raw/processed"
)

INDEX_DIR = PROCESSED_DIR / "index"

# Embedding and retrieval settings.
EMBEDDING_MODEL = (
    "sentence-transformers/paraphrase-multilingual-mpnet-base-v2"
)

TOP_K = 5

# COMMAND ----------

def load_index(index_dir):
    """Load saved vectors and matching chunk metadata."""

    vectors = np.load(index_dir / "embeddings.npy")

    with (index_dir / "chunks.jsonl").open(encoding="utf-8") as file:
        records = [json.loads(line) for line in file if line.strip()]

    if len(records) != len(vectors):
        raise ValueError("Vector and metadata counts do not match.")

    return vectors, records

# COMMAND ----------

def embed_query(question, model_name=EMBEDDING_MODEL):
    """Encode a question with the same model used for document chunks."""

    from sentence_transformers import SentenceTransformer

    model = SentenceTransformer(model_name)
    return model.encode(
        [question],
        convert_to_numpy=True,
        normalize_embeddings=True,
    )[0].astype("float32")

# COMMAND ----------

def retrieve(question, vectors, records, top_k=TOP_K):
    """Return the most similar chunks using cosine similarity."""

    query_vector = embed_query(question)
    scores = vectors @ query_vector
    selected = np.argsort(scores)[::-1][:top_k]

    return [
        {**records[index], "score": float(scores[index])}
        for index in selected
    ]

# COMMAND ----------

def build_prompt(question, retrieved_chunks):
    """Build a prompt that requires answers to use retrieved evidence."""

    context = "\n\n".join(
        f"[Page {item['page']}] {item['text']}"
        for item in retrieved_chunks
    )

    return f"""
Answer the question using only the supplied annual-report context.
If the context does not contain the answer, say so.
Answer in the language used by the question.
Cite the relevant page number(s).

Context:
{context}

Question:
{question}
""".strip()

# COMMAND ----------

def generate_answer(prompt, model, base_url, api_key):
    """Call an OpenAI-compatible chat-completions endpoint."""

    from openai import OpenAI

    client = OpenAI(api_key=api_key, base_url=base_url)
    response = client.chat.completions.create(
        model=model,
        messages=[{"role": "user", "content": prompt}],
        temperature=0,
    )

    return response.choices[0].message.content

# COMMAND ----------

# Load the index and test retrieval before configuring a generation model.
vectors, records = load_index(INDEX_DIR)

question = "Wat zegt Jumbo over haar strategie?"
retrieved = retrieve(question, vectors, records)

for item in retrieved:
    print(f"Page {item['page']} | Score {item['score']:.3f}")
    print(item["text"][:500])
    print("-" * 60)

# COMMAND ----------

# Configure these values using Databricks secrets or environment variables.
# Do not put API keys directly in this notebook.
#
# MODEL_NAME = "your-model-name"
# MODEL_BASE_URL = "your-openai-compatible-base-url"
# MODEL_API_KEY = dbutils.secrets.get(
#     scope="your-secret-scope",
#     key="your-secret-key",
# )
#
# prompt = build_prompt(question, retrieved)
# answer = generate_answer(
#     prompt, MODEL_NAME, MODEL_BASE_URL, MODEL_API_KEY
# )
# print(answer)
