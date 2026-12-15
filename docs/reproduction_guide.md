# Reproduction guide

This guide explains how to reproduce the Jumbo Annual Report RAG baseline using Databricks, Python and Ollama.

The project uses Databricks for document processing and local inference for question answering. Some paths and configuration settings must be adapted to the user's environment.

## 1. Prerequisites

You need:

- A Git installation.
- A Databricks workspace with permission to run the project notebooks and access storage.
- The Jumbo 2025 annual report PDF, obtained through a lawful source.
- Python and a terminal.
- Ollama installed locally.
- Sufficient memory to run `gemma3:4b`.
- The project repository.

The original experiment used an Apple M1 MacBook Air with 8 GB unified memory. Performance may differ on other hardware.

## 2. Clone the repository

Open a terminal and run:

```bash
git clone https://github.com/Anthony-N-Kamau/Jumbo-annual-report-RAG.git
cd Jumbo-annual-report-RAG
```

Review the configuration files in `configs/` before running the notebooks.

## 3. Prepare Databricks

### Upload the source document

Upload the annual report PDF to an appropriate storage location in your Databricks workspace.

The original experiment used:

`/Volumes/jumbo_intelligence/knowledge/raw/Jumbo_annual_report_2025.pdf`

This is a workspace-specific path. Replace it with the path used in your own environment.

### Run the notebooks

Import the notebooks from the `notebooks/` directory and execute them in numerical order.

| Notebook | Purpose |
|---|---|
| `01_environment_setup.py` | Prepare the environment |
| `02_document_ingestion.py` | Extract text from the PDF |
| `03_visual_extraction.py` | Render selected low-text pages |
| `04_chunking_and_metadata.py` | Create text chunks and metadata |
| `05_embedding_and_indexing.py` | Generate embeddings and prepare the index |
| `06_rag_pipeline.py` | Test evidence retrieval |
| `07_model_comparison.py` | Model-comparison scaffolding |
| `08_rag_evaluation.py` | Prepare and validate evaluation data |

The original processing workflow produced:

- `jumbo_pages.jsonl`
- `jumbo_chunks.jsonl`
- Rendered page images in `visuals/`
- Embedding and index files in `index/`

The processed files were stored under:

`/Volumes/jumbo_intelligence/knowledge/raw/processed/`

The exact paths and storage permissions must be adapted for another workspace.

**Important:** The visual extraction notebook renders selected pages, but OCR and full visual-question answering are not implemented in the baseline.

## 4. Prepare the local Python environment

Download the processed chunk file from Databricks and place it in:

`data/processed/jumbo_chunks.jsonl`

Ensure that the corresponding evaluation files are available:

- `data/evaluation/questions.json`
- `data/evaluation/ground_truth.json`

Create and activate a virtual environment from the repository directory:

```bash
python -m venv .venv
source .venv/bin/activate
```

Install the project dependencies:

```bash
pip install -r requirements.txt
```

Use the dependency versions documented by the project when available.

## 5. Prepare the embedding model and local index

The baseline uses:

`sentence-transformers/paraphrase-multilingual-mpnet-base-v2`

The embedding model produces 768-dimensional vectors.

The local retrieval pipeline uses normalized embeddings and cosine similarity.

Follow the embedding preparation workflow in Notebook 05 and the local retrieval implementation in:

`src/retrieval/vector_search.py`

The original local experiment used 669 chunks and generated an embedding array with the shape `(669, 768)`.

Ensure that the local chunk data and embedding array correspond to the same dataset and chunk order.

## 6. Install and prepare Ollama

Install Ollama from:

https://ollama.com/

Download the generation model:

```bash
ollama pull gemma3:4b
```

Make sure the Ollama service is running before starting the evaluation.

Verify that the model is available:

```bash
ollama list
```

The baseline uses local Ollama inference, so an external LLM API key is not required.

## 7. Run the experiment

From the repository directory, activate the virtual environment if it is not already active.

Run:

```bash
python scripts/run_model_comparison.py --output results/gemma3_4b_evaluation.jsonl
```

Despite the script's historical filename, the completed experiment evaluates only Gemma3:4B.

The script:

1. Loads the evaluation questions.
2. Loads the document chunks and embedding model.
3. Retrieves the five most relevant chunks for each question.
4. Sends the question and retrieved evidence to Gemma3:4B.
5. Records the generated answer, retrieved chunks and generation time.
6. Saves the results in JSONL format.

The expected output file is:

`results/gemma3_4b_evaluation.jsonl`

The local results directory is excluded from Git.

## 8. Review the evaluation results

The evaluation contains 20 questions:

- 10 Dutch questions.
- 10 English questions.
- 10 underlying topics represented in both languages.

Review the generated answers against:

`data/evaluation/ground_truth.json`

The experiment also records the retrieved chunk identifiers, page references and similarity scores.

The original baseline used manual inspection to identify incomplete answers, reporting-year confusion, missed evidence and unsupported generated information.

See `docs/evaluation_protocol.md` for the evaluation methodology and `docs/experiment_log.md` for the recorded findings.

## 9. Reproduction considerations

The following details may affect reproduction:

- Databricks storage paths and workspace permissions differ between environments.
- Model downloads require an internet connection.
- Local generation speed depends on hardware and memory.
- Model and dependency versions can affect results.
- The annual report PDF and processed document data are not included in the repository.
- The exact source PDF checksum and some experiment environment metadata were not recorded.

Consequently, reproducing the workflow does not guarantee identical generated answers or execution times.

## 10. Future extensions

The current baseline intentionally uses a relatively simple architecture.

Possible future extensions include:

- Testing additional generation models.
- Improving the evaluation dataset and supporting evidence annotations.
- Introducing formal retrieval and answer-quality metrics.
- Adding OCR and visual-question answering.
- Exploring hybrid search and reranking.
- Testing the system on additional annual reports.

These extensions are recommendations, not requirements for reproducing the current baseline.
