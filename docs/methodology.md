# Research methodology

## Research questions

**RQ1 — Bilingual retrieval:** How effectively can the system retrieve relevant evidence when questions are asked in Dutch and English about a Dutch-language report?

**RQ2 — Answer generation:** Given identical evidence, how do the selected LLMs differ in factual correctness, faithfulness, completeness, language quality, and citation quality?

**RQ3 — Visual evidence:** Does adding OCR and/or visual extraction improve performance on questions that depend on charts, infographics, or other visual elements?

**RQ4 — Operational performance:** What are the latency and usage-cost differences between the selected models under the tested conditions?

## Experimental design

Use three clearly separated experiments:

1. **Retrieval experiment:** measure whether the retriever finds the reference evidence.
2. **Controlled generation comparison:** give both LLMs the same questions, prompt, and exact ordered retrieved evidence.
3. **Visual extraction ablation:** compare text-only evidence against text-plus-visual evidence for a predefined set of visual questions.

Do not combine these into one score without reporting the component results.

## Evaluation set construction

Start with a pilot set, then expand to a target of approximately 50–100 manually verified questions if time and document coverage permit. This is a proposed target, not a claim that the dataset already exists.

Balance the set across:
- Dutch and English question wording;
- factual lookup and multi-hop questions;
- numeric questions;
- visual-evidence questions;
- answerable and unanswerable questions.

For each item, record the exact supporting page(s), evidence IDs, reference answer, expected answer language, and question category. Have a human verify the reference answer against the PDF.

Avoid writing questions that reveal the answer in their wording. Keep a held-out test set that is not used to tune chunking, prompts, or retrieval settings.

## Controlled comparison protocol

1. Freeze the evaluation dataset and record its version/hash.
2. Freeze the extraction, chunking, embedding, and retrieval configuration.
3. Retrieve evidence once per question and save the exact ordered evidence.
4. Submit the same evidence and equivalent prompt to both models.
5. Use matched generation settings where the providers expose equivalent controls.
6. Record non-equivalent settings and provider-specific defaults.
7. Run each model under the same retry, timeout, and error-handling policy.
8. Preserve raw outputs and metadata.
9. Evaluate outputs blind to model identity where practical.

If one provider cannot accept a setting supported by the other, report the mismatch rather than implying perfect equivalence.

## Visual extraction ablation

For visual questions, create two evidence conditions:
- **Text-only:** native text and tables extracted without OCR/vision-derived descriptions of the target visual.
- **Text + visual:** the same text evidence plus OCR/vision-derived visual evidence.

Keep question wording and model settings fixed. Record exactly which visual pages and regions were processed. Human-check chart values, units, legends, axes, and footnotes.

## Analysis

Report:
- aggregate metrics;
- per-language metrics;
- per-question-type metrics;
- text-only versus visual-augmented results;
- error examples and qualitative analysis;
- confidence intervals or bootstrap intervals where feasible;
- sample size and missing/failed runs.

Do not claim statistical significance from a small convenience sample without an appropriate analysis.

## Reproducibility controls

Version prompts, configs, evaluation data, and code. Record source checksum and dependency versions. Save random seeds where applicable. Hosted model updates can change outputs even when the visible model name remains the same; report run dates and exact provider model identifiers.
