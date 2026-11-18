---
name: Applying a turn cap after the fact changed measured success
kind: finding
attached_to:
  - {to: record-harness-version, as: evidence+}
---
Truncating one harness's trials at 100 calls after the fact changed its success from 82.2% to 76.7%, so a turn cap not enforced live is confused with the treatment.

## Sources
- notes/items/harnesstax-github-io.md: the note's check of the HarnessTax data
- sources/repos/rbartoli__harnesstax-replication.md: data/stage4/summary.md; all six truncated trials were solved on the full run

## History
- 2026-11-16 b32: created from HarnessTax
- 2026-11-18 b151: Sources line from the harnesstax-replication repo study; statement unchanged
