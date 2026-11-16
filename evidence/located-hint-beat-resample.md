---
name: A hint naming the failed check beat resampling and a value-bearing hint
kind: finding
attached_to:
  - {to: feedback-names-the-failure, as: evidence+}
---
Rolling a failed run back and retrying: a plain resample recovered 16%, a hint naming the failed check without values 45% (n=55), and a hint with values 36%; only the named-check hint survived Bonferroni correction.

## Sources
- notes/items/arxiv-org-abs-2608-02464.md: Table 4; arithmetic booking task on 7B models; transfer to code is a hypothesis

## History
- 2026-11-16 b33: created from Real-Time Detection and Repair of LLM Agent Failures
