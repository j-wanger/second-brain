---
name: Split policy into atomic rules, each with a verbatim reference code checks
kind: technique
attached_to:
  - {to: quote-bound-judgment, as: technique}
---
Split compound policy rules into atomic items bound to tools, each with a verbatim reference that must be an exact substring of the policy; reject items without one, and diff the document against quoted text to find orphan rules.

## Sources
- notes/items/arxiv-org-abs-2507-16459.md: gen_spec_v2/refmatch.py; near misses snap to the closest bullet or are dropped

## History
- 2026-11-16 b41: created from the ToolGuard paper
