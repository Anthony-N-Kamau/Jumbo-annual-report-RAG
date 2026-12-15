"""Vector retrieval for the Jumbo annual report."""

import json
from pathlib import Path

import numpy as np
import torch
from sentence_transformers import SentenceTransformer


def load_chunks(path):
    """Load report chunks from a JSONL file."""
    with Path(path).open(encoding="utf-8") as file:
        return [json.loads(line) for line in file if line.strip()]


def load_embedding_model(model_id):
    """Load the multilingual embedding model."""
    device = "mps" if torch.backends.mps.is_available() else "cpu"
    print(f"Loading embedding model on: {device}")
    return SentenceTransformer(model_id, device=device)


def build_index(chunks, model, batch_size=8):
    """Create normalized embeddings for all chunks."""
    texts = [chunk["text"] for chunk in chunks]

    embeddings = model.encode(
        texts,
        batch_size=batch_size,
        normalize_embeddings=True,
        convert_to_numpy=True,
        show_progress_bar=True,
    )

    return np.asarray(embeddings, dtype=np.float32)


def retrieve(query, chunks, embeddings, model, top_k=5):
    """Retrieve the most relevant chunks using cosine similarity."""
    query_embedding = model.encode(
        [query],
        normalize_embeddings=True,
        convert_to_numpy=True,
    )[0]

    scores = embeddings @ query_embedding
    top_indices = np.argsort(scores)[::-1][:top_k]

    return [
        {
            **chunks[index],
            "similarity_score": float(scores[index]),
        }
        for index in top_indices
    ]
