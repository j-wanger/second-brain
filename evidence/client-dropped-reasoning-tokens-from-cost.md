---
name: A client library left reasoning tokens out of a reported cost
kind: finding
attached_to:
  - {to: check-the-scoring-instrument, as: evidence+}
---
A reported $6.32 benchmark cost was wrong because the model client library left reasoning tokens out of its token counts; a later version of the model cost about $37 on the same benchmark.

## Sources
- sources/repos/Aider-AI__aider.md: 2025-05-07 gemini-cost post; the original model can no longer be re-run, so the true cost is unknown; $37 is for a newer version, given only as a possibly relevant comparison

## History
- 2026-11-17 b87: created from the aider repo note
