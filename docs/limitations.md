## Limitations observed in the Gemma3:4B experiment

The initial evaluation of 20 questions identified several practical limitations.

### Retrieval and ground-truth quality

- Only 6 of 20 questions (30%) had an exact match between the expected supporting chunk IDs and the retrieved chunk IDs in the top five results.
- This is an exact identifier matching diagnostic, not a definitive Recall@5 score. Alternative chunks may contain equivalent evidence.
- At least one ground-truth reference appears incorrect: Q001 references `page_26_chunk_0`, whereas `page_4_chunk_0` contains the relevant commercial strategy passage.
- These inconsistencies limit the reliability of retrieval evaluation.

### Answer quality

Manual inspection identified the following issues:

- Incomplete answers, including omission of one sustainability theme.
- Confusion between reporting years, resulting in incorrect attribution of financial or sustainability figures.
- Failure to retrieve or use relevant information about due diligence and employees.
- Incorrect financial answers and unsupported generated information.

These observations are qualitative. A formal automated answer-accuracy score was not calculated.

### Language and dataset coverage

- The evaluation contains 20 questions but only 10 underlying topics, with each topic represented in Dutch and English.
- This provides a basic bilingual test but does not establish consistent performance across a broad range of Dutch and English questions.
- Dutch and English performance were not separately scored.

### Model and hardware constraints

- The experiment used one local model, `gemma3:4b`, on an Apple M1 MacBook Air with 8 GB unified memory.
- Results cannot establish that this model is better than alternative models.
- Average generation time was 16.87 seconds per question, with a median of 15.66 seconds.
- These timings are specific to the tested hardware and configuration.

### Overall assessment

The experiment demonstrates a functioning local RAG pipeline, but answer accuracy, evidence retrieval and reporting-year attribution require improvement before the system could be relied upon for factual business analysis.

The findings should be interpreted as an initial learning and evaluation baseline, not as evidence of production readiness.



## External validity

Results apply to the specific source PDF, extraction pipeline, index, prompts, models, and run dates tested. They should not be generalised beyond those conditions without additional experiments.

## Responsible interpretation

The RAG system is a research prototype. It is not a substitute for checking the annual report itself, professional advice, or official company disclosures. Users should inspect cited pages for consequential decisions.
