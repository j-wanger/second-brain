---
name: Applying a turn cap after the fact changed measured success
kind: finding
attached_to:
  - {to: record-harness-version, as: evidence+}
---
Truncating one harness's trials at 100 calls after the fact changed its success from 82.2% to 76.7%, so a turn cap not enforced live is confused with the treatment.

## Sources
- notes/items/harnesstax-github-io.md: the note's check of the HarnessTax data

## History
- 2026-11-16 b32: created from HarnessTax
- 2026-11-18 b151: Sources line from the harnesstax-replication repo study; statement unchanged
- 2026-11-18 f-b151: verifier b151 (log 20253): the harnesstax-github-io note line already sources this 82.2% to 76.7% result from the same data; rbartoli__harnesstax-replication line removed; statement unchanged
