# Databricks notebook source
# /// script
# [tool.databricks.environment]
# environment_version = "6"
# ///
# MAGIC %md
# MAGIC # 07 - Model Comparison
# MAGIC Compare two generation models with identical questions and retrieved context.
# MAGIC Keep retrieval settings, prompts and decoding parameters fixed.

# COMMAND ----------

from pathlib import Path
import json
import os
import pandas as pd

# Use the existing processed directory in Unity Catalog.
PROCESSED_DIR = Path(
    "/Volumes/jumbo_intelligence/knowledge/raw/processed"
)

INDEX_DIR = PROCESSED_DIR / "index"
OUTPUT_DIR = PROCESSED_DIR / "experiments"

# Create the experiment output directory.
dbutils.fs.mkdirs(str(OUTPUT_DIR))

# COMMAND ----------

# Model endpoints are configuration placeholders.
MODEL_CONFIG = {
    "GPT": {
        "model": os.getenv("GPT_MODEL_NAME", ""),
        "base_url": os.getenv("GPT_BASE_URL", ""),
        "api_key_env": "GPT_API_KEY",
    },
    "Qwen": {
        "model": os.getenv("QWEN_MODEL_NAME", ""),
        "base_url": os.getenv("QWEN_BASE_URL", ""),
        "api_key_env": "QWEN_API_KEY",
    },
}

# COMMAND ----------

def load_questions(path):
    """Load evaluation questions from a JSON file."""

    with Path(path).open(encoding="utf-8") as file:
        return json.load(file)

# COMMAND ----------


def run_model_comparison(questions, retrieve_fn, prompt_fn, generate_fn):
    """Run both models against the same retrieved context."""

    results = []

    for question_record in questions:
        question = question_record["question"]
        question_id = question_record["question_id"]

        # Retrieve context once so both models receive identical evidence.
        context = retrieve_fn(question)
        prompt = prompt_fn(question, context)

        # Preserve retrieval ranking while removing duplicate pages.
        retrieved_pages = list(dict.fromkeys(
            item["page"] for item in context
        ))

        for model_label, config in MODEL_CONFIG.items():
            api_key = os.getenv(config["api_key_env"])

            if not all([config["model"], config["base_url"], api_key]):
                print(f"Skipping {model_label}: configuration incomplete.")
                continue

            answer = generate_fn(
                prompt,
                config["model"],
                config["base_url"],
                api_key,
            )

            results.append({
                "question_id": question_id,
                "question": question,
                "model": model_label,
                "answer": answer,
                "retrieved_pages": retrieved_pages,
            })

    return results


# COMMAND ----------

# Connect this notebook to the shared functions in Notebook 06.
# Load the same question set for both models.
#
# QUESTIONS_FILE = "/Volumes/.../questions.json"
# questions = load_questions(QUESTIONS_FILE)
#
# results = run_model_comparison(
#     questions,
#     retrieve_fn=lambda q: retrieve(q, vectors, records),
#     prompt_fn=build_prompt,
#     generate_fn=generate_answer,
# )

# COMMAND ----------

# Save comparison results after running the experiment.
def save_results(results, output_dir=OUTPUT_DIR):
    """Save model outputs as JSON Lines."""

    output_dir.mkdir(parents=True, exist_ok=True)
    output_file = output_dir / "model_comparison.jsonl"

    with output_file.open("w", encoding="utf-8") as file:
        for result in results:
            file.write(json.dumps(result, ensure_ascii=False) + "\n")

    return output_file

# COMMAND ----------

print("Model comparison notebook prepared.")
print("Configure both endpoints before running the experiment.")
