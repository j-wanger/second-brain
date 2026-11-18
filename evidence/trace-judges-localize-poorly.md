---
name: Model judges found where long agent traces went wrong poorly
kind: finding
attached_to:
  - {to: deterministic-baseline-first, as: evidence+}
  - {to: label-first-unrecoverable-step, as: evidence-}
---
On 148 annotated agent traces, the best model judge reached joint span-and-category accuracy 0.18 on GAIA and 0.05 on SWE-Bench; three of eight models could not fit the SWE traces, and every metric fell as input grew.

## Sources
- notes/items/arxiv-org-abs-2505-08638.md: TRAIL, Table 1 and 5.1.3; SWE traces average about 620K-730K tokens; context handling failures scored near 0 F1 for nearly every model; of 841 annotated errors, 42% were formatting or instruction non-compliance, partly induced with output limits
- sources/repos/patronus-ai__trail-benchmark.md: README headline: 148 traces, 841 errors, best model only 11% accuracy at localizing and categorizing; the metric and per-model numbers are not in the repo text

## History
- 2026-11-17 b76: created from TRAIL
- 2026-11-17 f-b76: TRAIL Sources line gets the error mix from the dropped trace-errors-mostly-format (verifier b76, log 11685)
- 2026-11-18 b148: Sources line from the TRAIL repo study
