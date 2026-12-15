# Data documentation

## Source document

The project uses the Dutch-language Jumbo 2025 annual report supplied by the project owner.

Original workspace path (not portable):

```text
/Volumes/jumbo_intelligence/knowledge/raw/Jumbo_annual_report_2025.pdf
```

Each reproducing user must obtain the source independently through a lawful route and upload it to a location they control. The repository should not contain the PDF unless redistribution rights have been confirmed.

## Source manifest

Create a manifest for every source file. Do not fill values from memory; calculate or verify them from the exact file used.

| Field | Value |
|---|---|
| Document title | Jumbo 2025 annual report |
| Source language | Dutch |
| File name | `Jumbo_annual_report_2025.pdf` |
| Page count | TODO: verify against the exact PDF |
| Publication date | TODO: verify from the PDF |
| File SHA-256 | TODO: calculate |
| Acquisition source / URL | TODO: record |
| Access date | TODO: record |
| Redistribution status | TODO: verify |
| Extraction software and version | TODO: record |

## Derived data

Derived data may include:
- extracted page text;
- page images or rendered page crops;
- OCR output;
- detected tables, figures, and chart descriptions;
- chunks and chunk metadata;
- embeddings and index records;
- evaluation questions, references, and labels;
- model responses and evaluation results.

Keep raw and intermediate data out of Git unless there is a clear, documented reason to publish them and permission to do so. Do not commit credentials, private workspace exports, or personal data.

## Page-level provenance

Every extracted text block, table, figure, OCR result, and chunk should retain:
- source document identifier and checksum;
- one-based PDF page number;
- extraction method (`native_text`, `ocr`, `table`, `figure_caption`, `vision_description`, etc.);
- stable element identifier;
- bounding box when available;
- language where known;
- extraction tool and version.

For multi-page elements, store both start and end page.

## Evaluation data format

Keep evaluation data versioned and separate from model outputs. Suggested JSONL record:

```json
{
  "question_id": "Q001",
  "question": "Voorbeeldvraag / Example question",
  "question_language": "nl",
  "answer_language": "nl",
  "evidence_type": "text",
  "question_type": "factual",
  "reference_answer": "TODO: human-verified answer",
  "supporting_pages": [12],
  "supporting_evidence_ids": ["page12-block03"],
  "answerable": true,
  "notes": ""
}
```

Allowed initial values should be documented and kept consistent:
- `question_language`: `nl` or `en`;
- `answer_language`: `nl` or `en`;
- `evidence_type`: `text`, `visual`, or `mixed`;
- `question_type`: `factual`, `multi_hop`, `numeric`, `visual_interpretation`, or `unanswerable`;
- `answerable`: boolean.

Do not translate reference answers mechanically without human review. For cross-language questions, ensure the expected answer is faithful to the source rather than a literal translation of a question.

## Data quality checks

Before a run:
1. Confirm the PDF checksum matches the source manifest.
2. Confirm page numbering is consistent between PDF rendering and extraction.
3. Sample-check extracted text against rendered pages.
4. Inspect OCR on pages with small, rotated, low-contrast, or embedded text.
5. Verify chart values and units against the original visual.
6. Check that each evaluation question has a defensible evidence reference.
7. Freeze the evaluation-set version before comparing models.
