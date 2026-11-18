---
name: Code summaries and signatures lost most behavioral signal
kind: finding
attached_to:
  - {to: raw-value-summary-key, as: evidence+}
---
On 45 behavioral questions about held-out code, the source answered 27/45, model summaries 4/45 (from both a 3B and a frontier summarizer) and signatures 6/45.

## Sources
- notes/items/arxiv-org-abs-2607-09691.md: probes in Section 4; the README quotes 30/45 vs 3/45 from an earlier results file

## History
- 2026-11-16 b18: created from the act-context study
- 2026-11-17 b132: Sources line added from the act-context repository note
- 2026-11-18 f-b132: integrallis__act-context line removed (verifier b132, log 18263): the same probe result is counted twice
