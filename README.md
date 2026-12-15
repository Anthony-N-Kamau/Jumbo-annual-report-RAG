# Jumbo Annual Report RAG

A reproducible, bilingual (Dutch/English) retrieval-augmented generation (RAG) research project built around the Dutch-language **Jumbo 2025 annual report**.

The project investigates how reliably two language models answer questions about the report when they receive the same retrieved evidence. It also evaluates retrieval quality and the handling of information contained in charts, infographics, and other visual elements.

> **Project status:** documentation and project protocol. Replace every `TODO` or `TBD` value with a verified value before publishing experimental claims.

## Research objectives

1. Retrieve relevant evidence from a Dutch annual report for questions written in Dutch or English.
2. Generate answers in the user's requested language, while preserving the meaning of the Dutch source.
3. assess whether visual information (for example, charts and infographics) contributes evidence that text extraction alone misses.
4. Compare two selected LLMs under controlled, documented conditions.
5. Evaluate retrieval, answer quality, faithfulness, bilingual performance, visual-question performance, latency, and cost.
6. Make the workflow reproducible by other users with their own Databricks workspace and model credentials.

## Scope and source

- **Primary source:** Jumbo 2025 annual report, a Dutch-language PDF.
- **Source file location in the original developer workspace:** `/Volumes/jumbo_intelligence/knowledge/raw/Jumbo_annual_report_2025.pdf`
- **Public distribution:** do not commit or redistribute the PDF unless its licence and redistribution rights have been checked. See [`data/README.md`](data/README.md).
- **Platform:** Databricks. Reproduction instructions must be checked against the current capabilities and limits of the user's Databricks edition.

The path above is an example from the original workspace. It will not exist in another user's workspace.

## Repository layout

```text
Jumbo-annual-report-RAG/
├── README.md
├── LICENSE
├── .gitignore
├── requirements.txt
├── configs/
│   ├── ingestion.yaml
│   ├── chunking.yaml
│   ├── embedding.yaml
│   ├── retrieval.yaml
│   ├── models.yaml
│   └── evaluation.yaml
├── notebooks/
├── src/
├── data/
│   ├── README.md
│   └── evaluation/
├── results/
└── docs/
    ├── architecture.md
    ├── methodology.md
    ├── reproduction_guide.md
    ├── limitations.md
    ├── evaluation_protocol.md
    ├── model_cards.md
    ├── experiment_log.md
    └── contribution_guide.md
```

The folders for notebooks, source code, tests, and configurations can be added incrementally. This documentation package does not claim that those implementations already exist.

## Experimental fairness

For a valid model comparison, both models must receive the same:
- evaluation questions;
- retrieved chunks and their order;
- system and user prompt content;
- evidence/context budget, as far as the APIs allow;
- generation settings where equivalent settings exist.

Run a separate comparison if the models use different retrieval pipelines. Do not mix retrieval differences with generation-model differences in a single model comparison.

## Evaluation

Use a frozen, versioned evaluation set with human-verified reference answers and supporting page references. Report results separately for:
- Dutch questions and English questions;
- text-answerable and visual-evidence questions;
- factual lookup, multi-hop reasoning, numerical/chart interpretation, and unanswerable questions.

See [`docs/evaluation_protocol.md`](docs/evaluation_protocol.md).

## Reproducibility

A reproduction must record software versions, source PDF checksum, extraction settings, chunking settings, embedding model, index/retriever configuration, model identifiers, prompts, generation parameters, evaluation-set version, and run timestamp. Hosted model behaviour may change over time; exact output reproducibility cannot be guaranteed unless model versions and serving behaviour are fixed.

See [`docs/reproduction_guide.md`](docs/reproduction_guide.md).

## Responsible use

This project is an information-retrieval and model-evaluation experiment, not an authoritative statement about Jumbo. Answers should cite report pages or extracted evidence. If the report does not support an answer, the system should say so rather than inventing information.

## License and data

Choose a repository licence only after deciding what you own and are permitted to license. A code licence does not grant rights to the annual report, extracted images, or third-party material. See [`data/README.md`](data/README.md) and add a licence file only after making that decision.

## Current status checklist

- [ ] Confirm source PDF version and SHA-256 checksum.
- [ ] Confirm PDF use and redistribution conditions.
- [ ] Complete the environment and dependency specification.
- [ ] Implement extraction and retain page-level provenance.
- [ ] Implement text and visual extraction paths.
- [ ] Build and freeze the bilingual evaluation set.
- [ ] Select and document two model endpoints.
- [ ] Run controlled model comparison.
- [ ] Run retrieval and answer evaluations.
- [ ] Publish results with limitations and reproduction instructions.
