---
name: The same models passed more maintainability cases as agents than as one-shot calls
kind: finding
attached_to:
  - {to: record-harness-version, as: evidence+}
---
On maintainability probes, the same model passed more cases in agent mode than through a one-shot API call: Claude Opus 4.6 14/24 against 8/24, GPT-5.3-Cx 13/24 against 7/24, Gemini 3.1 Pro 10/21 against 8/21.

## Sources
- sources/repos/ucr-riple__NITR.md: docs/model_case_pass_matrix.csv; one pass or fail per cell, no seeds; the two modes also differ in tool access and context

## History
- 2026-11-18 b161: created from the NITR repo note
