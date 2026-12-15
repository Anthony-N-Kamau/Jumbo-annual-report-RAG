# Experiment log

Create a new dated entry for each meaningful run. Never overwrite prior run records.

## Run record template

### Identification
- Run ID: `TODO`
- Date/time (UTC): `TODO`
- Git commit: `TODO`
- Operator: `TODO`
- Experiment type: `retrieval` / `controlled_generation` / `visual_ablation` / `end_to_end`

### Source and data
- Source document ID: `jumbo_annual_report_2025`
- PDF SHA-256: `TODO`
- Evaluation-set version/hash: `TODO`
- Number of questions: `TODO`
- Excluded/failed questions and reasons: `TODO`

### Pipeline configuration
- Extraction tool/version: `TODO`
- OCR/vision model/version: `TODO`
- Chunking strategy and parameters: `TODO`
- Embedding model/version: `TODO`
- Index identifier/version: `TODO`
- Retrieval method and `k`: `TODO`
- Prompt-template version: `TODO`

### Models
- Model A exact identifier and parameters: `TODO`
- Model B exact identifier and parameters: `TODO`
- Provider/API versions: `TODO`

### Results
- Retrieval metrics: `TODO`
- Model A answer metrics: `TODO`
- Model B answer metrics: `TODO`
- Dutch subgroup: `TODO`
- English subgroup: `TODO`
- Visual subgroup: `TODO`
- Latency and usage: `TODO`
- Errors and retries: `TODO`

### Deviations and observations
- Deviations from protocol: `TODO`
- Important failure cases: `TODO`
- Interpretation: `TODO`
- Follow-up actions: `TODO`

---

## Experiment 001 — Gemma3:4B end-to-end evaluation

### Identification
- Run ID: `jumbo-gemma3-4b-eval-001`
- Date: `2026-12-15`
- Exact run time (UTC): Not recorded.
- Git commit: Not recorded.
- Operator: Project owner.
- Experiment type: `end_to_end`
- Status: Completed.

### Source and data
- Source document ID: `jumbo_annual_report_2025`
- PDF SHA-256: Not recorded.
- Evaluation-set version/hash: Not recorded.
- Number of questions: 20.
- Dataset composition: 10 Dutch questions and 10 English questions, covering 10 underlying topics.
- Excluded/failed questions: None reported. All 20 questions were processed.

### Pipeline configuration
- Extraction tool: PyMuPDF (`pymupdf`); exact version not recorded.
- OCR/vision: OCR disabled. Low-text pages were identified for visual review.
- Chunking strategy and parameters: Chunked annual-report text with page and chunk metadata; exact parameter values not recorded in this run record.
- Embedding model: `sentence-transformers/paraphrase-multilingual-mpnet-base-v2`
- Embedding dimensions: 768.
- Vector index: 669 chunks, with locally generated normalized embeddings.
- Retrieval method: Dense vector retrieval using cosine similarity.
- Retrieval `k`: 5.
- Reranking: Disabled.
- Prompt-template version: Not separately versioned.
- Generation: Local Ollama inference.

### Models
- Model A: `gemma3:4b`
- Model parameters:
  - Temperature: 0
  - Seed: 42
  - Maximum predicted tokens: 500
  - Thinking: Disabled
- Model B: Not evaluated in the completed experiment.
- Provider/API: Ollama local API, version `0.40.22`.
- Hardware: Apple M1 MacBook Air with 8 GB unified memory.

### Results

#### Retrieval diagnostic
- Exact supporting chunk-ID matches: 6 out of 20 questions (30%).
- This is an exact identifier matching diagnostic, not a definitive Recall@5 metric.
- Some ground-truth evidence identifiers may be incorrect or incomplete.
- Other retrieved chunks may contain equivalent evidence even when their identifiers do not match the reference.
- Semantic relevance was not comprehensively scored across all retrieved results.

#### Answer quality — manual observations
- Correct or apparently correct answers: Q001, Q002, Q004, Q011, Q012, Q014 and Q017.
- Q011 was not fully inspected, so this classification is provisional.
- Incomplete answers: Q005 and Q015 omitted one of the five sustainability themes.
- Reporting-year or numerical confusion: Q006, Q007, Q010, Q016 and Q020.
- Missed relevant information: Q008, Q009, Q018 and Q019.
- Financial misanswer and unsupported information: Q003 and Q013.

These classifications are preliminary manual observations, not results from a formal automated answer-scoring metric.

#### Latency
- Questions processed: 20.
- Average generation time: 16.87 seconds.
- Median generation time: 15.66 seconds.
- Total generation time: 337.34 seconds (approximately 5 minutes 37 seconds).
- Dutch and English subgroup latency: Not separately calculated.
- Token usage totals: Not separately reported.

#### Errors and retries
- All 20 questions produced experiment records.
- No failed questions were reported in the completed run.
- Individual answer-quality failures are documented above.

### Deviations and observations

#### Important failure cases
1. The model sometimes confused reporting years and selected figures from earlier reporting periods.
2. Some answers omitted relevant information even when the annual report contained the answer.
3. The model occasionally failed to retrieve or use the appropriate supporting evidence.
4. Financial questions exposed a risk of unsupported or incorrect generation.
5. The retrieval diagnostic exposed potential inconsistencies in the ground-truth evidence identifiers.

#### Interpretation
The experiment demonstrates that a local multilingual RAG pipeline can retrieve annual-report passages and generate answers in Dutch and English.

However, the results also show that successful execution does not guarantee factual accuracy, completeness or correct attribution of reporting periods.

The exact chunk-ID diagnostic indicates that the evaluation references and retrieval results need careful interpretation. The 30% figure should not be presented as definitive retrieval recall.

The experiment provides a useful beginner-level baseline, rather than evidence of production-ready performance.

#### Follow-up actions
- Preserve the experiment output at `results/gemma3_4b_evaluation.jsonl`.
- Document the manual answer-quality observations.
- Record the limitations of the retrieval diagnostic.
- Explain the ground-truth inconsistencies and potential evaluation bias.
- Recommend improvements for future work without expanding the scope of this baseline project.
