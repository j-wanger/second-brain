---
name: After compaction a host re-attached only each skill's first 5,000 tokens
kind: finding
attached_to:
  - {to: small-always-loaded-layer, as: evidence+}
---
One host's auto-compaction re-attaches only the first 5,000 tokens of each invoked skill, under a 25,000-token budget. A longer skill's later steps vanish silently and the agent improvises; the fix keeps the skill as dispatch and moves steps into references.

## Sources
- sources/repos/umputun__revmux.md: docs/backlog/skill-md-past-the-compaction-reattach-ceiling.md; one host's behaviour, stated by the author

## History
- 2026-11-18 b161: created from the revmux repo note
