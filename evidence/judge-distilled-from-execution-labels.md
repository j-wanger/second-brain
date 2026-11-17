---
name: Train a model judge only on verdicts that match execution
kind: technique
attached_to:
  - {to: deterministic-baseline-first, as: technique}
---
Calibrate a model judge against a deterministic oracle: keep only teacher trajectories whose verdict matched the execution label, cap negatives at 4:1, and fine-tune the judge on them.

## Sources
- notes/items/arxiv-org-abs-2606-28436.md: Dockerless Section 2.3; a 9B judge fine-tuned on GLM-5 trajectories over 3.7K issues; the note judges the fine-tuning out of scope where models are pinned

## History
- 2026-11-17 f-b72: created (verifier b72, missed item): the extracted technique was never resolved
