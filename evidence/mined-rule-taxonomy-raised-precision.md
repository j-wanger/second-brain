---
name: A rule taxonomy mined from past reviews raised reviewer precision
status: dropped
kind: finding
attached_to:
  - {to: induce-routines-from-successes, as: evidence+}
---
Training an LLM code reviewer with a taxonomy of 219 rules in about 40 categories, mined from accepted static-analysis rules and human review comments, raised offline precision from 16.8% to 57.0% at the same data volume.

## Sources
- notes/items/arxiv-org-abs-2501-15134.md: BitsAI-CR Table 2; the offline judge is the system's own base model, and the ablation text (54.5 to 67.1) contradicts the table

## History
- 2026-11-16 b32: created from BitsAI-CR
- 2026-11-16 f-b32: dropped (verifier b32, log 4276): a fine-tuning taxonomy mined from human review comments is not an agent organizing its own successful runs into lessons; no idea covers structuring a reviewer's training data by mined rules
