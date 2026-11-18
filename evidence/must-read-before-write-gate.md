---
name: Refuse a write to a record the agent has not read
kind: technique
attached_to:
  - {to: enforce-advice-at-action-points, as: technique}
---
A stateful gate refuses a write to any record not read this session, and its refusal names the read to call.

## Sources
- notes/items/arxiv-org-abs-2607-07405.md: src/gates/state/; its separate effect is not reported
- sources/repos/continuedev__continue.md: the cn CLI edit tool refuses a file not read this session and names the read tool; unmeasured
- sources/repos/cvikasreddy__reason-less-verify-more-code.md: src/gates/state/must_read_before_write.py keys reads by read tool and record id; rejection says to call the read tool first

## History
- 2026-11-16 b33: created from Reason Less, Verify More
- 2026-11-17 b120: Sources line from the Continue repo study; statement unchanged
- 2026-11-17 b120: Sources line from the Reason Less, Verify More code repo; statement unchanged
