---
name: Hash exact bytes at staging and re-check them when read
kind: technique
attached_to:
  - {to: bind-check-to-hash, as: technique}
---
Hash the exact raw bytes at staging, not normalised text, record that this run validated them, and re-verify the hash at read time before dispatch to the judge.

## Sources
- notes/items/arxiv-org-abs-2611-02676.md: control P2; the recording stub hashes raw bytes at invocation and refuses on a missing or mismatched expectation

## History
- 2026-11-16 b19: created from the judge input-assurance paper
