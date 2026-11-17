---
name: A rushed agent estimated numbers from truncated reads
kind: finding
attached_to:
  - {to: grade-by-world-evidence, as: evidence+}
  - {to: tool-output-states-its-limits, as: evidence-}
---
All 4 rejections by a default-fail completion verifier were wrong content from one large-log statistics task: the rushed model estimated numbers from truncated read results instead of computing over the full data with code.

## Sources
- sources/repos/Qin-sor__agent-context-lab.md: README labelled gaps, 84 runs on deepseek-chat; the truncation note itself told the model to process the full data with run_python

## History
- 2026-11-17 b102: created from the agent-context-lab repo note
- 2026-11-17 f-b102: also attached as evidence- to tool-output-states-its-limits (verifier b102, log 14735): the truncation note stated its limit and the agent still estimated from truncated data; rewording proposed
