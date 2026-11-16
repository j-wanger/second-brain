---
name: Letter-choice scoring hid progress the open form showed
status: dropped
kind: finding
attached_to:
  - {to: open-output-over-multiple-choice, as: evidence+}
---
On small models, letter-choice MMLU had monotonicity 0.09 over training, while the cloze form, which scores the answer text itself, had 0.95.

## Sources
- notes/items/arxiv-org-abs-2406-10229.md: Madaan et al., section 3.3; small pretraining checkpoints

## History
- 2026-11-16 b16: created from the benchmark-variance study
- 2026-11-16 f-b16: dropped (verifier b16: cloze scoring still ranks the offered options by likelihood, so it is not open output, and the finding is that letter format hid progress on weak models, not that choices hint at answers); no idea in the store covers answer-format sensitivity of a metric
