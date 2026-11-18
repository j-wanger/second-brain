---
name: Demote summary claims that track tool output more than user text
kind: technique
attached_to:
  - {to: derived-knowledge-checkable-against-origin, as: technique}
---
Keep user turns typed; after compaction, score each user-attributed summary claim by token overlap with user turns and with tool results, and demote it to unattributed if it tracks tool output more by 0.15. Caught 77%, demoted 2% legitimate.

## Sources
- notes/items/arxiv-org-abs-2610-29869.md: Compaction Laundering E9; false-positive corpus only 4 sessions, threshold unexplained, no adaptive attacker

## History
- 2026-11-16 b19: created from Compaction Laundering
- 2026-11-18 b149: Sources line from the flat-compaction-attacks repo study
- 2026-11-18 f-b149: verifier b149 (log 19910): the paper note already cites this technique; the paper note of the same study (this repository is its artifact) already holds this on the item, so one study was cited twice; the code's default margin (0.25) differs from the 0.15 the paper's E9 run used, flagged for the owner rather than stored as a second source; pixee__flat-compaction-attacks-oct-2027 line removed; statement unchanged
