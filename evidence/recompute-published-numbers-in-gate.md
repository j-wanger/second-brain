---
name: Recompute every published number from released rows in the test gate
kind: technique
attached_to:
  - {to: check-the-scoring-instrument, as: technique}
---
Recompute every published number from the released per-task rows with one script in the test gate that exits non-zero on any mismatch, and drop refusal or skipped rows from denominators (19% of rows in one environment).

## Sources
- sources/repos/DylanZSZ__Memory-Collapse-Eval.md: results/verify_numbers.py; read, not run
- sources/repos/qyb156__PoisonedSkills.md: analysis/reproduce.py checks a SHA-256 manifest, recomputes rates with Wilson intervals on both denominators and raises if counts differ from the paper

## History
- 2026-11-17 b92: created from the Memory-Collapse-Eval repo study
- 2026-11-18 b150: Sources line from the PoisonedSkills repo study; statement unchanged
