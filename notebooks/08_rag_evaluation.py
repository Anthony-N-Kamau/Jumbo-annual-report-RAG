# Databricks notebook source
# MAGIC %md
# MAGIC # 08 - RAG Evaluation
# MAGIC
# MAGIC Evaluate retrieval ranking and compare generated answers
# MAGIC against human-verified reference answers.

# COMMAND ----------

from pathlib import Path
import json
import pandas as pd

# Define evaluation data locations.
PROJECT_ROOT = Path("/Volumes/jumbo_intelligence/knowledge")

QUESTIONS_FILE = PROJECT_ROOT / "evaluation/questions.json"
GROUND_TRUTH_FILE = PROJECT_ROOT / "evaluation/ground_truth.json"

RESULTS_FILE = (
    PROJECT_ROOT
    / "processed/experiments/model_comparison.jsonl"
)

# COMMAND ----------

def load_json(path):
    """Load a JSON file containing a list of records."""

    with path.open(encoding="utf-8") as file:
        data = json.load(file)

    if not isinstance(data, list):
        raise ValueError(f"Expected a JSON list in {path}")

    return data


def load_jsonl(path):
    """Load JSON Lines experiment results."""

    with path.open(encoding="utf-8") as file:
        return [json.loads(line) for line in file if line.strip()]


# COMMAND ----------

def recall_at_k(retrieved_pages, relevant_pages, k=5):
    """Calculate the proportion of relevant pages retrieved in top-k."""

    if not relevant_pages:
        return None

    retrieved = set(retrieved_pages[:k])
    relevant = set(relevant_pages)

    return len(retrieved & relevant) / len(relevant)


def reciprocal_rank(retrieved_pages, relevant_pages):
    """Calculate the reciprocal rank of the first relevant page."""

    relevant = set(relevant_pages)

    for rank, page in enumerate(retrieved_pages, start=1):
        if page in relevant:
            return 1 / rank

    return 0.0


# COMMAND ----------

def evaluate_retrieval(results, ground_truth, k=5):
    """Evaluate retrieval performance using question IDs."""

    truth_by_id = {
        item["question_id"]: item.get("relevant_pages", [])
        for item in ground_truth
    }

    evaluations = []

    for result in results:
        question_id = result.get("question_id")
        relevant_pages = truth_by_id.get(question_id, [])

        if not relevant_pages:
            continue

        retrieved_pages = result.get("retrieved_pages", [])

        evaluations.append({
            "question_id": question_id,
            "model": result.get("model"),
            f"recall_at_{k}": recall_at_k(
                retrieved_pages, relevant_pages, k
            ),
            "reciprocal_rank": reciprocal_rank(
                retrieved_pages, relevant_pages
            ),
        })

    return pd.DataFrame(evaluations)


# COMMAND ----------

# Load data only when all required files exist.
if QUESTIONS_FILE.exists() and GROUND_TRUTH_FILE.exists():
    questions = load_json(QUESTIONS_FILE)
    ground_truth = load_json(GROUND_TRUTH_FILE)

    print(f"Questions loaded: {len(questions)}")
    print(f"Ground-truth records loaded: {len(ground_truth)}")
else:
    print("Evaluation datasets are not yet available.")

# COMMAND ----------

# Run retrieval evaluation when experiment results exist.
if RESULTS_FILE.exists() and ground_truth:
    results = load_jsonl(RESULTS_FILE)
    metrics = evaluate_retrieval(results, ground_truth, k=5)

    display(metrics)

    if not metrics.empty:
        display(metrics.groupby("model").mean(numeric_only=True))
else:
    print("Retrieval evaluation is waiting for reviewed data and results.")

# COMMAND ----------

# Human evaluation should assess:
# - factual correctness
# - completeness
# - faithfulness to retrieved evidence
# - citation and page accuracy
# - Dutch or English language quality

print("Evaluation framework prepared.")
