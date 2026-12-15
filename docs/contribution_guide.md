# Contribution guide

## Principles

- Keep the pipeline modular and easy to reproduce.
- Prefer small functions with clear inputs and outputs.
- Add short comments where they explain non-obvious operations.
- Preserve source-page provenance through every transformation.
- Keep secrets, raw PDFs, and private workspace data out of Git.
- Do not report unverified performance claims.

## Changes

For each change:
1. Explain the problem or research question.
2. Update the relevant configuration or documentation.
3. Add or update tests for changed behaviour.
4. Run the relevant tests and record the result.
5. Update the experiment log if the change affects experimental results.

## Evaluation changes

Do not change the evaluation set after viewing test outputs without creating a new version and documenting the change. Keep tuning data separate from held-out test data.

## Pull requests

Include:
- purpose and summary;
- files/configurations changed;
- tests run;
- impact on reproducibility;
- any new dependencies;
- whether results need to be rerun.
