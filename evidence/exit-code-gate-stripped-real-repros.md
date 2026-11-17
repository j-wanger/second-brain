---
name: An exit-code gate stripped many real reproductions as false
kind: finding
attached_to:
  - {to: check-the-scoring-instrument, as: evidence+}
---
A gate judging reproductions by exit code stripped 174 claims as false, but 56 of those had Traceback, Error or FAILED in their output; scripts printing their own errors exited 0, so the rate measured exit codes, not truth.

## Sources
- notes/items/arxiv-org-abs-2608-04804.md: Scrouting receipts (handoffs_stripped.jsonl), read by the note's author; the reading of the 56 is the note's inference

## History
- 2026-11-16 b51: created from Scrouting
