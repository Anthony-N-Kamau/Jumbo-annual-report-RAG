"""Compare local Ollama models using identical retrieved evidence."""

import argparse
import json
import time
import urllib.request
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import numpy as np

from src.retrieval.vector_search import (
    load_chunks,
    load_embedding_model,
    retrieve,
)

MODELS = ["gemma3:4b"]
OLLAMA_URL = "http://localhost:11434/api/chat"
EMBEDDING_MODEL = "sentence-transformers/paraphrase-multilingual-mpnet-base-v2"


def call_ollama(model_name, question, context):
    """Generate an answer using Ollama's local chat API."""
    system_prompt = (
        "Je bent een nauwkeurige assistent voor het jaarverslag van Jumbo. "
        "Beantwoord vragen uitsluitend met de verstrekte broninformatie. "
        "Verzin geen feiten. Als informatie ontbreekt, zeg dat expliciet. "
        "Geef een beknopt antwoord in de gevraagde taal. "
        "Vermeld de gebruikte chunk-ID's en paginanummers."
    )

    user_prompt = (
        f"Gewenste antwoordtaal: {question['answer_language']}\n\n"
        f"Broninformatie:\n{context}\n\n"
        f"Vraag: {question['question']}"
    )

    payload = {
        "model": model_name,
        "messages": [
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_prompt},
        ],
        "stream": False,
        "think": False,
        "keep_alive": "10m",
        "options": {
            "temperature": 0,
            "seed": 42,
            "num_predict": 500,
        },
    }

    request = urllib.request.Request(
        OLLAMA_URL,
        data=json.dumps(payload).encode("utf-8"),
        headers={"Content-Type": "application/json"},
        method="POST",
    )

    start = time.perf_counter()

    with urllib.request.urlopen(request, timeout=600) as response:
        result = json.loads(response.read().decode("utf-8"))

    elapsed = time.perf_counter() - start

    return {
        "answer": result["message"]["content"].strip(),
        "generation_time_seconds": round(elapsed, 2),
        "prompt_tokens": result.get("prompt_eval_count"),
        "completion_tokens": result.get("eval_count"),
    }


def unload_model(model_name):
    """Ask Ollama to unload a model after its experiment run."""
    payload = {
        "model": model_name,
        "prompt": "",
        "keep_alive": 0,
    }

    request = urllib.request.Request(
        "http://localhost:11434/api/generate",
        data=json.dumps(payload).encode("utf-8"),
        headers={"Content-Type": "application/json"},
        method="POST",
    )

    with urllib.request.urlopen(request, timeout=120):
        pass


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--limit", type=int, default=20)
    parser.add_argument("--output", default="results/comparison.jsonl")
    args = parser.parse_args()

    questions = json.loads(
        Path("data/evaluation/questions.json").read_text(encoding="utf-8")
    )[:args.limit]

    chunks = load_chunks("data/processed/jumbo_chunks.jsonl")
    embeddings = np.load("data/processed/jumbo_embeddings.npy")
    embedding_model = load_embedding_model(EMBEDDING_MODEL)

    output_path = Path(args.output)
    output_path.parent.mkdir(parents=True, exist_ok=True)

    print(f"Questions: {len(questions)}")
    print(f"Models: {MODELS}")
    print(f"Output: {output_path}")

    with output_path.open("w", encoding="utf-8") as output_file:
        for model_name in MODELS:
            print(f"\n===== MODEL: {model_name} =====")

            for question in questions:
                retrieved = retrieve(
                    question["question"],
                    chunks,
                    embeddings,
                    embedding_model,
                    top_k=5,
                )

                context = "\n\n".join(
                    f"[{item['chunk_id']}, page {item['page']}]\n{item['text']}"
                    for item in retrieved
                )

                print(f"\n{question['question_id']}: {question['question']}")

                try:
                    generation = call_ollama(model_name, question, context)

                    record = {
                        "model": model_name,
                        "question_id": question["question_id"],
                        "question": question["question"],
                        "question_language": question["question_language"],
                        "answer_language": question["answer_language"],
                        "question_type": question["question_type"],
                        "answer": generation["answer"],
                        "generation_time_seconds": generation[
                            "generation_time_seconds"
                        ],
                        "prompt_tokens": generation["prompt_tokens"],
                        "completion_tokens": generation["completion_tokens"],
                        "retrieved_chunks": [
                            {
                                "chunk_id": item["chunk_id"],
                                "page": item["page"],
                                "similarity_score": item["similarity_score"],
                            }
                            for item in retrieved
                        ],
                    }

                    output_file.write(json.dumps(record, ensure_ascii=False) + "\n")
                    output_file.flush()

                    print("Time:", generation["generation_time_seconds"], "seconds")
                    print("Answer:", generation["answer"][:500])

                except Exception as error:
                    print(f"ERROR for {question['question_id']}: {error}")
                    raise

            unload_model(model_name)
            print(f"Unloaded {model_name}")

    print("\nExperiment completed.")


if __name__ == "__main__":
    main()
