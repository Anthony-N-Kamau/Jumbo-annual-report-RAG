# System architecture

## Overview

The system is organised as a traceable pipeline:

```text
Annual report PDF
       |
       v
Document inventory and checksum
       |
       +-------------------------------+
       |                               |
       v                               v
Native text / layout extraction    Page rendering
       |                               |
       v                               v
Text blocks and tables             OCR / visual inspection
       |                               |
       +---------------+---------------+
                       |
                       v
            Normalisation and provenance
                       |
                       v
              Chunking and metadata
                       |
                       v
                Embedding model
                       |
                       v
               Vector / hybrid search
                       |
User question --> language handling
                       |
                       v
                Top-k evidence
                       |
                       v
             Fixed RAG prompt template
                       |
              +--------+--------+
              |                 |
              v                 v
           Model A            Model B
              |                 |
              +--------+--------+
                       |
                       v
           Answers, citations, telemetry
                       |
                       v
          Retrieval and answer evaluation
```

## Components and contracts

### 1. Source manager
Input: PDF path and source manifest.  
Output: source identifier, checksum, page count, and source metadata.

The pipeline should fail early if the configured file is missing or its checksum differs from the manifest.

### 2. Extraction
Extract native PDF text and layout-aware elements first. Render pages for visual analysis where needed. OCR and vision descriptions should be stored as derived evidence, not silently merged into native text.

Each element must preserve page number and extraction method.

### 3. Normalisation
Normalise whitespace and encoding without changing meaning. Preserve original Dutch wording. Do not remove units, signs, decimal separators, footnotes, or table headers.

### 4. Chunking
Create chunks that preserve semantic boundaries where possible. Avoid separating table values from headers, chart values from labels, or footnotes from the claims they qualify. Store chunk IDs and page provenance.

### 5. Indexing and retrieval
The retrieval layer should expose a stable interface that accepts a query and returns ranked evidence records. Record the embedding model, index version, similarity function, filters, and `k`.

If hybrid search is used, record lexical and vector components and their fusion method.

### 6. Generation
The generation layer receives a fixed prompt template and an ordered evidence list. It should:
- answer in the requested language;
- use only the supplied report evidence for report-specific claims;
- cite page numbers;
- distinguish direct evidence from inference;
- state when evidence is insufficient;
- avoid fabricating figures or citations.

### 7. Evaluation
Evaluate retrieval separately from generation. Save raw model responses, retrieved evidence IDs, timing, token usage, and evaluation labels where available.

## Model comparison boundary

For the primary LLM comparison, freeze retrieval outputs and replay exactly the same evidence to both models. This isolates generation-model differences.

A separate end-to-end comparison may compare complete systems, but must be labelled as such because retrieval and generation effects are then confounded.

## Suggested evidence record

```json
{
  "evidence_id": "doc1-p012-b003",
  "document_id": "jumbo_annual_report_2025",
  "page_start": 12,
  "page_end": 12,
  "element_type": "text",
  "extraction_method": "native_text",
  "text": "TODO: extracted source text",
  "language": "nl",
  "bbox": null
}
```

## Observability

For every question, log:
- question ID and exact question;
- detected/requested language;
- retrieval run and index version;
- ordered evidence IDs, page numbers, and scores;
- prompt-template version;
- model provider and exact model identifier;
- generation parameters;
- response text and citations;
- latency and token/cost fields when available;
- evaluation labels and evaluator identity/type.

Do not log secrets or unnecessary personal data.
