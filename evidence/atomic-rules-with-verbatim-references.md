---
name: Split policy into atomic rules, each with a verbatim reference code checks
kind: technique
attached_to:
  - {to: quote-bound-judgment, as: technique}
---
Split compound policy rules into atomic items bound to tools, each with a verbatim reference that must be an exact substring of the policy; reject items without one, and diff the document against quoted text to find orphan rules.

## Sources
- notes/items/arxiv-org-abs-2507-16459.md: gen_spec_v2/refmatch.py; near misses snap to the closest bullet or are dropped
- sources/repos/AgentToolkit__toolguard.md: refmatch.py repairs quotes by exact, case-insensitive and split matching, then snaps at ratio 0.6 or drops

## History
- 2026-11-16 b41: created from the ToolGuard paper
- 2026-11-17 b86: Sources line from the ToolGuard repo note
