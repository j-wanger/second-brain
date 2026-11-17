---
name: Switch to another plan when code or error repeats
kind: technique
attached_to:
  - {to: retry-only-on-the-cause, as: technique}
---
After a failed run, compare the code and error string with every earlier attempt under this plan; an exact match on either means the plan is stuck: move to the next plan and clear the history, with no model call.

## Sources
- notes/items/arxiv-org-abs-2409-05001.md: decide_direction.py

## History
- 2026-11-16 b49: created from PairCoder
