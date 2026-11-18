---
name: Demote summary claims that track tool output more than user text
kind: technique
attached_to:
  - {to: derived-knowledge-checkable-against-origin, as: technique}
---
Keep user turns typed; after compaction, score each user-attributed summary claim by token overlap with user turns and with tool results, and demote it to unattributed if it tracks tool output more by 0.15. Caught 77%, demoted 2% legitimate.

## Sources
- notes/items/arxiv-org-abs-2610-29869.md: Compaction Laundering E9; false-positive corpus only 4 sessions, threshold unexplained, no adaptive attacker
- sources/repos/pixee__flat-compaction-attacks-oct-2027.md: validator.py, PROVENANCE_CONTRAST with a default margin of 0.25, not 0.15; ungrounded claims are relabelled, not deleted, so a strict matcher loses no information

## History
- 2026-11-16 b19: created from Compaction Laundering
- 2026-11-18 b149: Sources line from the flat-compaction-attacks repo study
