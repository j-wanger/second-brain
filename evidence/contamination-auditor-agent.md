---
name: Probe a model for familiarity with the test answers
aliases: [contamination auditor]
kind: technique
attached_to:
  - {to: benchmark-contamination, as: technique}
---
Give an auditor agent the task description, gold answer and task ID, and have it question the target model open-endedly to bring out familiarity, such as reproducing the answer or naming the task.

## Sources
- notes/items/latent-space-reading-end-swe-bench-verified.md: used by OpenAI on two benchmarks; the note proposes a one-line probe per module instead of a running auditor

## History
- 2026-11-16 b9: created from the SWE-bench Verified retirement writeup
- 2026-11-16 f-b9: reattached from freeze-memory-before-scoring to the new idea benchmark-contamination (verifier b9: a probe for answers memorised in the weights belongs with the contamination idea)
