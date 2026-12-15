# Databricks notebook source
# /// script
# [tool.databricks.environment]
# environment_version = "6"
# ///
# MAGIC %md
# MAGIC # 08 - RAG Evaluation
# MAGIC
# MAGIC Evaluate retrieval ranking and compare generated answers
# MAGIC against human-verified reference answers.

# COMMAND ----------


from pathlib import Path
import json
import pandas as pd

# Locate the project repository.
PROJECT_ROOT = next(
    (
        path
        for path in [Path.cwd(), *Path.cwd().parents]
        if (path / "configs/evaluation.yaml").exists()
        and (path / "src/config.py").exists()
    ),
    None,
)

if PROJECT_ROOT is None:
    raise FileNotFoundError("Could not locate the project root.")

# Load evaluation data from the project repository.
QUESTIONS_FILE = PROJECT_ROOT / "data/evaluation/questions.json"
GROUND_TRUTH_FILE = PROJECT_ROOT / "data/evaluation/ground_truth.json"

# Store evaluation results in Unity Catalog.
PROCESSED_DIR = Path(
    "/Volumes/jumbo_intelligence/knowledge/raw/processed"
)

RESULTS_DIR = PROCESSED_DIR / "experiments"
RESULTS_FILE = RESULTS_DIR / "model_comparison.jsonl"

# Create the results directory.
dbutils.fs.mkdirs(str(RESULTS_DIR))

# Check that the evaluation files exist.
if not QUESTIONS_FILE.is_file():
    raise FileNotFoundError(
        f"Questions file not found: {QUESTIONS_FILE}"
    )

if not GROUND_TRUTH_FILE.is_file():
    raise FileNotFoundError(
        f"Ground-truth file not found: {GROUND_TRUTH_FILE}"
    )

print(f"Project root: {PROJECT_ROOT}")
print(f"Questions: {QUESTIONS_FILE}")
print(f"Ground truth: {GROUND_TRUTH_FILE}")
print(f"Results: {RESULTS_FILE}")


# COMMAND ----------


def load_questions(path):
    """Load evaluation questions from a JSON file."""

    with Path(path).open(encoding="utf-8") as file:
        return json.load(file)


def load_ground_truth(path):
    """Load ground-truth evaluation records."""

    with Path(path).open(encoding="utf-8") as file:
        return json.load(file)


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
        item["question_id"]: item.get("supporting_pages", [])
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

# COMMAND ----------

questions = load_questions(QUESTIONS_FILE)

print("Questions loaded:", len(questions))
print("Unique question IDs:", len({
    item["question_id"] for item in questions
}))
print("Dutch questions:", sum(
    item["question_language"] == "nl" for item in questions
))
print("English questions:", sum(
    item["question_language"] == "en" for item in questions
))

# COMMAND ----------

ground_truth = load_ground_truth(GROUND_TRUTH_FILE)

print("Ground-truth records:", len(ground_truth))
print("Unique question IDs:", len({
    item["question_id"] for item in ground_truth
}))

question_ids = {item["question_id"] for item in questions}
ground_truth_ids = {item["question_id"] for item in ground_truth}

print("Matching IDs:", question_ids == ground_truth_ids)
print("Missing ground truth:", question_ids - ground_truth_ids)
print("Unmatched ground truth:", ground_truth_ids - question_ids)

# COMMAND ----------


