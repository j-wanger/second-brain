---
name: The whole specification in context scored below retrieval
kind: finding
attached_to:
  - {to: keep-loaded-context-small, as: evidence+}
---
With an 8B model and 24k context writing API tests, pasting the whole specification instead of retrieving its top 5 parts lowered planted-bug detection from 12.0% to 7.1%.

## Sources
- sources/repos/SohailTSM__Requirements-as-the-Oracle.md: mid-project report; FastAPI vague, single run per variant against a 3-run default; preliminary

## History
- 2026-11-17 b105: created from the Requirements-as-the-Oracle repo study
