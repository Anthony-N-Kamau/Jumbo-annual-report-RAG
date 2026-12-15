# Decision log

Record design decisions that affect reproducibility. Add entries; do not silently rewrite old decisions.

| Date | Decision | Alternatives considered | Rationale | Consequence |
|---|---|---|---|---|
| TODO | Use Dutch annual report as primary corpus | TODO | Project scope | Single-document external validity |
| TODO | Compare two LLMs with frozen evidence | End-to-end-only comparison | Isolates generation differences | Retrieval evaluated separately |
| TODO | Keep source PDF outside Git unless redistribution rights are confirmed | Commit PDF | Avoid unverified redistribution | Reproducer obtains source independently |
| TODO | Preserve page-level provenance | Chunk text without page metadata | Enables auditable citations | Metadata required at extraction time |
