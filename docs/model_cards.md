# Model cards and configuration record

Complete one card for each model tested. Do not use a family name alone where an exact endpoint/model identifier is available.

## Model A

| Field | Value |
|---|---|
| Provider | TODO |
| Exact model/API identifier | TODO |
| API or endpoint version | TODO |
| Access date / run date | TODO |
| Region | TODO |
| Context window | TODO: verify from provider |
| Temperature | TODO |
| Top-p | TODO / not supported |
| Maximum output tokens | TODO |
| Other decoding parameters | TODO |
| Prompt-template version | TODO |
| Retry and timeout policy | TODO |
| Usage accounting | TODO |
| Known provider-side transformations | TODO |

### Intended use
Answer questions about the source report using supplied retrieved evidence, with page citations and requested-language output.

### Evaluation
Add measured results and failure examples after evaluation. Do not pre-populate this section with assumptions.

### Known limitations
Record provider documentation limitations, API constraints, and observed failures.

## Model B

| Field | Value |
|---|---|
| Provider | TODO |
| Exact model/API identifier | TODO |
| API or endpoint version | TODO |
| Access date / run date | TODO |
| Region | TODO |
| Context window | TODO: verify from provider |
| Temperature | TODO |
| Top-p | TODO / not supported |
| Maximum output tokens | TODO |
| Other decoding parameters | TODO |
| Prompt-template version | TODO |
| Retry and timeout policy | TODO |
| Usage accounting | TODO |
| Known provider-side transformations | TODO |

### Intended use
Same task and evidence contract as Model A.

### Evaluation
Add measured results and failure examples after evaluation.

### Known limitations
Record provider documentation limitations, API constraints, and observed failures.

## Fair-comparison checklist

- [ ] Same evaluation question text.
- [ ] Same ordered evidence IDs and evidence text.
- [ ] Same prompt content and prompt version.
- [ ] Same requested output language.
- [ ] Equivalent context and output budgets, or differences disclosed.
- [ ] Equivalent decoding settings where supported, or differences disclosed.
- [ ] Same timeout, retry, and failure policy.
- [ ] Model identity hidden from human evaluators where practical.
