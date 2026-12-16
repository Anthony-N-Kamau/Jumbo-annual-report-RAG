# Jumbo Annual Report RAG

A beginner-level Retrieval-Augmented Generation (RAG) project that uses AI to answer questions about the Dutch-language Jumbo 2025 annual report.

The project demonstrates how to extract information from a document, retrieve relevant passages and use a local language model to generate answers in Dutch and English.

## 1. Project overview

The objective is to explore whether a RAG system can provide useful, evidence-based answers about a company's annual report.

The project uses:

- **Source document:** Jumbo 2025 annual report.
- **Document processing:** Databricks and PyMuPDF.
- **Embedding model:** `paraphrase-multilingual-mpnet-base-v2`.
- **Vector retrieval:** Cosine similarity.
- **Language model:** Gemma3:4B.
- **Local inference:** Ollama.
- **Programming language:** Python.

The system retrieves the five most relevant text passages and supplies them to the language model as context for answering a question.

## Project screenshots

### 1. Jumbo annual report

![Jumbo annual report](screenshots/jumbo_annual_report_2025.png)

### 2. Databricks workspace

![Databricks workspace](screenshots/workspace.png)

### 3. Databricks Jobs and Pipelines

![Databricks Jobs and Pipelines](screenshots/jobs_and_pipelines.png)

### 4. Unity Catalog and processed outputs

![Unity Catalog and processed outputs](screenshots/catalog_and_outputs.png)

## 2. How it works

The project follows these steps:

1. **Document ingestion:** Load the annual report PDF.
2. **Text extraction:** Extract text while preserving page references.
3. **Visual extraction:** Render selected pages containing relatively little extracted text for potential visual inspection. OCR is not implemented.
4. **Chunking:** Divide the extracted text into smaller passages.
5. **Embedding:** Convert the passages into numerical vectors using a multilingual embedding model.
6. **Retrieval:** Find the five most relevant passages for a question.
7. **Generation:** Send the question and retrieved passages to Gemma3:4B through Ollama.
8. **Evaluation:** Compare generated answers with reference answers and inspect retrieval results.

## 3. Reproducing the project

The project uses two environments:

- Databricks for document processing and preparation.
- A local Python environment with Ollama for retrieval and answer generation.

### Requirements

- A Databricks workspace.
- Python and Git.
- Ollama installed locally.
- Sufficient memory to run Gemma3:4B locally.
- Access to the Jumbo 2025 annual report PDF.

### Step 1: Clone the repository

```bash
git clone https://github.com/Anthony-N-Kamau/Jumbo-annual-report-RAG.git
cd Jumbo-annual-report-RAG
```

### Step 2: Prepare Databricks

Import the notebooks from the `notebooks/` directory into your Databricks workspace.

Configure your Unity Catalog storage locations and upload the annual report PDF.

Run the notebooks in numerical order:

| Notebook | Purpose |
|---|---|
| 01 | Environment setup |
| 02 | Document ingestion |
| 03 | Visual extraction |
| 04 | Chunking and metadata |
| 05 | Embedding and indexing |
| 06 | RAG pipeline |
| 07 | Model comparison scaffolding |
| 08 | RAG evaluation |

The notebooks use paths from the original Databricks workspace. Adjust these paths and storage permissions for your own environment.

### Step 3: Set up the local Python environment

From the repository directory:

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

### Step 4: Prepare the local data

Download the processed chunk file from Databricks and place it in:

`data/processed/jumbo_chunks.jsonl`

Generate or obtain the corresponding local embeddings as described in `docs/reproduction_guide.md`.

### Step 5: Prepare Ollama

Install Ollama and download the generation model:

```bash
ollama pull gemma3:4b
```

Make sure the Ollama service is running before executing the experiment.

### Step 6: Run the evaluation

From the repository directory, with the virtual environment activated:

```bash
python scripts/run_model_comparison.py --output results/gemma3_4b_evaluation.jsonl
```

The script retrieves evidence for the evaluation questions, generates answers and saves the results in JSONL format.

See `docs/reproduction_guide.md` for further configuration details and troubleshooting.

**Note:** The annual report PDF and processed data are not included in the repository. You must obtain the source document and prepare the data yourself.

## 4. Experimental results

The initial experiment evaluated one generation model: **Gemma3:4B**.

The evaluation dataset contained 20 questions:
- 10 questions in Dutch.
- 10 questions in English.
- 10 underlying topics, each represented in both languages.

The retrieval pipeline contained 669 text chunks and returned the top five passages for each question.

### Generation performance

| Metric | Result |
|---|---:|
| Questions processed | 20 |
| Average generation time | 16.87 seconds |
| Median generation time | 15.66 seconds |
| Total generation time | 337.34 seconds |

These measurements were collected using an Apple M1 MacBook Air with 8 GB unified memory. They are specific to this hardware and configuration.

### Answer-quality findings

Manual inspection identified several types of errors:

| Finding | Questions | Observation |
|---|---|---|
| Apparently correct answers | Q001, Q002, Q004, Q011, Q012, Q014, Q017 | Answers appeared correct; Q011 was not fully inspected. |
| Incomplete answers | Q005, Q015 | One of the five sustainability themes was omitted. |
| Reporting-year or numerical confusion | Q006, Q007, Q010, Q016, Q020 | Figures were incorrectly attributed to reporting years or values. |
| Relevant information missed | Q008, Q009, Q018, Q019 | The model failed to provide expected information about due diligence or employees. |
| Incorrect financial answers | Q003, Q013 | The model failed to provide the expected figures and generated unsupported information. |

These categories represent preliminary manual observations, not formally calculated accuracy scores.

### Retrieval findings

An exact comparison of expected supporting chunk IDs against the retrieved top-five chunk IDs found:

- Exact matches: 6 out of 20.
- Exact identifier match rate: 30%.

This is **not a definitive Recall@5 score**. Some reference identifiers may be incorrect, and retrieved passages with different identifiers may contain equivalent evidence.

For example, the commercial strategy question referenced an incorrect expected chunk ID, although the relevant passage was retrieved from `page_4_chunk_0`.

Formal semantic retrieval metrics such as Precision@5, Recall@5 and MRR were not calculated.

## 5. Conclusions

The experiment demonstrates that it is possible to build a local bilingual RAG pipeline that processes a Dutch annual report, retrieves relevant passages and generates answers in Dutch and English.

However, the results also reveal important weaknesses:

- **Retrieval is not consistently reliable.** Relevant evidence was not always present in the retrieved passages.
- **Answer completeness is a challenge.** The model sometimes omitted important details.
- **Numerical accuracy needs improvement.** The model confused reporting periods and financial or sustainability figures.
- **Ground-truth quality matters.** Incorrect supporting evidence identifiers can distort retrieval evaluation.
- **Local generation has practical costs.** The model took approximately 17 seconds per question on the tested hardware.

The main conclusion is that a working RAG pipeline does not automatically produce reliable answers. The quality of the source extraction, retrieval, reference data and generation model all influence the final result.

The project provides a useful baseline for understanding these components, but its results do not establish production-level reliability.

## 6. Limitations

The current project has several limitations:

- It uses only one annual report.
- Only one generation model was evaluated.
- The evaluation dataset contains 20 questions covering 10 underlying topics.
- Answer quality was assessed manually rather than using a formal scoring framework.
- Retrieval evaluation was limited to exact chunk-ID matching and manual observations.
- OCR and full visual-question answering were not implemented.
- Hybrid search and reranking were not implemented.
- Some reporting-year and numerical errors remain unresolved.

The system should therefore be treated as an educational prototype. Generated answers should be checked against the original annual report before being used for consequential decisions.

More details are available in `docs/limitations.md`.

## 7. Future work

Possible improvements include:

1. **Improve evaluation data:** Review and validate reference answers and supporting evidence identifiers.
2. **Improve retrieval:** Experiment with chunking, hybrid search and reranking.
3. **Improve answer accuracy:** Investigate reporting-year confusion, numerical errors and incomplete responses.
4. **Formalise evaluation:** Introduce a consistent scoring rubric for correctness, faithfulness and completeness.
5. **Expand model evaluation:** Compare additional language models under controlled conditions.
6. **Improve visual understanding:** Introduce OCR and evaluate questions that depend on charts and infographics.
7. **Expand the dataset:** Test additional questions, documents and business topics.

These are recommendations for future development. They are not features implemented in the current project.

## 8. Repository documentation

| Document | Description |
|---|---|
| `docs/architecture.md` | System architecture |
| `docs/methodology.md` | Technical methodology |
| `docs/reproduction_guide.md` | Detailed reproduction instructions |
| `docs/evaluation_protocol.md` | Evaluation approach and measurements |
| `docs/experiment_log.md` | Recorded experiment results |
| `docs/limitations.md` | Limitations and threats to validity |
| `docs/model_cards.md` | Model information |
| `docs/decision_log.md` | Project decisions |

## 9. Data and licensing

The annual report PDF is not included in this repository.

Check the relevant copyright and redistribution conditions before sharing the PDF, extracted text or images.

The repository contains `LICENSE_DECISION_REQUIRED.md` because the project's code licensing decision has not yet been finalised. A code licence does not grant rights to the annual report or third-party material.

---

**Project purpose:** A reproducible learning project demonstrating the fundamentals of document-based RAG, bilingual retrieval, local LLM generation and practical evaluation.
