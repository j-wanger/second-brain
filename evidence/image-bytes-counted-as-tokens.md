---
name: An image counted as text tripped every context trigger
kind: finding
attached_to:
  - {to: check-a-setting-by-its-effect, as: evidence+}
---
Counting a tool-returned image as its stringified bytes estimated a 300 KB PNG at about 215,000 tokens, so one screenshot could fire tool-result clearing, the near-limit warning and a summarizing compaction.

## Sources
- sources/repos/pydantic__pydantic-ai.md: TOKEN_COUNTING_AUDIT.md; fixed by counting a file as a short reference

## History
- 2026-11-18 b150: created from the Pydantic AI repo study
