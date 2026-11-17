---
name: A model cascade's switch constants were hard-coded and counted calls as turns
kind: finding
attached_to:
  - {to: thresholds-need-provenance, as: evidence+}
---
Read in code, goose's cascade hard-coded 2 failures before fallback, 2 fallback turns and 3 lead turns with no measurement, and counted turns per model call, so the 3 lead turns could all fall inside the first user request.

## Sources
- notes/items/gh-aaif-goose-goose.md: deleted lead_worker.rs; inferred from the code path

## History
- 2026-11-17 b75: created from goose
