---
name: Check that a replay reproduces recorded results before re-grading
aliases: [fidelity check, mismatch threshold]
kind: technique
attached_to:
  - {to: check-the-scoring-instrument, as: technique}
---
Before re-grading archived runs, replay them through the pinned environment and confirm every recorded score is reproduced; fail the replay above a mismatch threshold. Classify each record by its content, not its position.

## Sources
- notes/items/arxiv-org-abs-2611-04399.md: Silent Instrument Errors, Appendix A; re-grading reproduced all 1,951 recorded rewards; the auditor's first pass classified by list position and missed 73 records
- notes/items/arxiv-org-abs-2610-16067.md: before trusting corrected rates the replay reproduced 137 labels and matched 33,402 tool observations exactly

## History
- 2026-11-16 b4: created from Silent Instrument Errors Reorder Agent Leaderboards
- 2026-11-16 b18: Sources line from When Agent Evaluation Becomes Unreliable; statement unchanged
