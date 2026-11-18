---
name: Pin a classifier's model version to the one its thresholds were tuned on
kind: technique
attached_to:
  - {to: record-harness-version, as: technique}
---
Ask a model classifier one atomic yes/no question per property with fixed per-question thresholds, pin the model version those thresholds were tuned on rather than a moving alias, and log every answer to JSONL for later retuning.

## Sources
- sources/repos/smixs__code-quality.md: skills/code-quality/references/jev.md and scripts/lib/jev.ts; 5000 ms timeout; notes are advisory; unmeasured

## History
- 2026-11-18 b156: created from the code-quality repo study
