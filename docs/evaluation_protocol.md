# Evaluation protocol

## 1. Retrieval metrics

Use human-labelled relevant evidence IDs for each question.

- **Recall@k:** proportion of relevant evidence items retrieved in the top `k`.
- **Precision@k:** proportion of top-`k` retrieved items judged relevant.
- **MRR:** reciprocal rank of the first relevant item, averaged over questions.
- **Evidence coverage:** whether the retrieved set contains all evidence needed for the reference answer. Define the annotation rule before scoring.

Report the chosen `k` values and relevance-judgement granularity (chunk, page, or evidence element).

## 2. Answer metrics

Use a combination of human review and automated assistance. Automated judges are not ground truth.

| Dimension | What to assess |
|---|---|
| Correctness | Is the answer factually consistent with the report? |
| Faithfulness | Are claims supported by the retrieved evidence? |
| Completeness | Does it cover the material parts of the question? |
| Citation accuracy | Do cited pages/evidence actually support the claims? |
| Language | Is the answer fluent and appropriate in the requested language? |
| Abstention | Does it abstain when the report/evidence does not support an answer? |

Define a scoring rubric before evaluating model outputs. Suggested 0–2 scale:
- `0`: incorrect, unsupported, or absent;
- `1`: partly correct or incomplete;
- `2`: correct and adequately supported.

Use `not_applicable` where a dimension genuinely does not apply; do not silently convert it to zero.

## 3. Hallucination and unsupported-claim review

Break answers into atomic factual claims. Mark each claim:
- supported by cited evidence;
- supported by retrieved evidence but citation missing/incorrect;
- contradicted by evidence;
- unsupported by supplied evidence;
- unverifiable from the report.

Report both answer-level and claim-level rates, with the denominator stated.

## 4. Bilingual evaluation

Score Dutch and English questions separately. Also check:
- answer language matches the requested language;
- translated answers preserve numbers, names, dates, units, and qualifications;
- Dutch source terminology is rendered consistently;
- the model does not treat an English question as permission to use outside facts.

## 5. Visual-question evaluation

For each visual question, record whether the answer depends on:
- text embedded in an image;
- chart axes, labels, legends, or plotted values;
- infographic relationships;
- a combination of visual and surrounding text.

Score numerical accuracy separately where chart values are involved. Verify every expected value against the original page image.

## 6. Operational metrics

Record:
- end-to-end latency and, where possible, retrieval and generation latency separately;
- input/output tokens or provider-equivalent usage;
- estimated cost and the pricing source/date;
- error rate, timeout rate, and retry count.

If provider pricing is unavailable or changes, report usage units and mark cost as unavailable rather than guessing.

## 7. Reporting template

Every report should include:
- evaluation-set version and sample size;
- source checksum;
- run date;
- code commit;
- extraction/chunking/retrieval config versions;
- exact model identifiers;
- prompt version;
- generation parameters;
- metric definitions;
- aggregate and subgroup results;
- failure examples;
- limitations and deviations from protocol.
