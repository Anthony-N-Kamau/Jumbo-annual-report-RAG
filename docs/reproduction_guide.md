# Reproduction guide

This guide is intentionally platform-aware but does not assume that every Databricks feature is available in every edition. Check the current Databricks documentation and workspace entitlements before selecting storage, model-serving, vector-search, or compute services.

## Prerequisites

- A Git client and access to this repository.
- A Databricks workspace with permissions to create and run the required resources.
- The Jumbo 2025 annual report PDF obtained through a lawful source.
- Access to two model endpoints/providers selected for the experiment.
- Credentials for those providers, stored in a supported secret manager or environment variables—not in source code or Git.
- Python/runtime versions specified by the project lock or requirements files.

## Setup

1. Clone the repository.
2. Review the project configuration files.
3. Obtain the source PDF independently.
4. Upload it to a storage location in your own workspace.
5. Set the PDF path in a local or workspace-specific configuration that is not committed.
6. Verify the PDF checksum against the source manifest you create.
7. Configure model credentials using your workspace's secret mechanism.
8. Install the pinned dependencies in the documented runtime.
9. Run the extraction smoke test before processing the full report.

## Suggested execution order

The eventual notebooks/scripts should follow this sequence:

1. Environment and permissions check.
2. Source validation and document inventory.
3. Native text and table extraction.
4. Page rendering and visual/OCR extraction.
5. Normalisation and provenance validation.
6. Chunking and metadata validation.
7. Embedding and index creation.
8. Retrieval evaluation.
9. Freeze retrieved evidence for the controlled LLM comparison.
10. Run both models.
11. Evaluate outputs.
12. Export results and environment metadata.

## Configuration and secrets

Keep non-secret experiment settings in versioned YAML configuration files. Keep secrets and workspace-specific paths outside Git. Provide an `.env.example` containing variable names only if environment variables are used.

Never place API keys, access tokens, workspace credentials, private keys, or service-principal secrets in notebooks, logs, screenshots, or commits.

## Verification

A reproduction is valid only if it records:
- repository commit hash;
- source PDF checksum;
- runtime and dependency versions;
- all configuration values;
- extraction and index identifiers;
- evaluation-set version/hash;
- exact model IDs and prompt version;
- run date and any deviations.

Run tests and a small smoke-test subset before a full evaluation.

## Portability notes

The original source path and workspace identifiers are not portable. Each user must set their own source path, compute configuration, secret references, and model endpoints. Document any Databricks edition restrictions encountered and provide a supported alternative where possible.

## Reproduction report

At the end, publish a report containing the verification metadata above, metric results, failed runs, and a concise list of steps that differed from this guide.
