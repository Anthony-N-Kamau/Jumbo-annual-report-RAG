# Limitations and threats to validity

This document should be updated as the implementation and experiments reveal concrete limitations.

## Source-document limitations

- The experiment covers one annual report and cannot establish performance on all Jumbo documents or other companies' reports.
- PDF extraction can lose reading order, table structure, footnotes, superscripts, or visual relationships.
- OCR and vision systems can misread small text, chart labels, decimal separators, colours, or legends.
- A page number can differ between the PDF viewer, printed page numbering, and extraction library indexing. Define and preserve a single citation convention.

## Retrieval limitations

- Chunk size, overlap, embedding model, and search configuration can materially affect retrieval.
- Similarity scores are not calibrated probabilities of relevance.
- A retrieved chunk may omit context needed to interpret a figure, footnote, or comparison.
- Retrieval metrics depend on the quality and granularity of human relevance labels.

## Model-comparison limitations

- Hosted models may change behind a stable public model name.
- Provider APIs may expose different context limits, decoding parameters, tokenisation, safety layers, and defaults.
- Equal parameter values do not guarantee equivalent decoding behaviour across providers.
- Automated LLM-as-judge scores can be biased by judge model, answer length, style, or model identity.
- A single run may not capture output variability. Repeated runs may be needed where stochasticity is enabled.

## Evaluation limitations

- Human reference answers and relevance labels may contain errors.
- A small evaluation set may not represent the full report or all question types.
- Aggregate scores can hide poor performance on English, Dutch, numeric, visual, or unanswerable questions.
- Cost estimates depend on provider pricing, region, discounts, and token accounting at the time of the run.

## External validity

Results apply to the specific source PDF, extraction pipeline, index, prompts, models, and run dates tested. They should not be generalised beyond those conditions without additional experiments.

## Responsible interpretation

The RAG system is a research prototype. It is not a substitute for checking the annual report itself, professional advice, or official company disclosures. Users should inspect cited pages for consequential decisions.
