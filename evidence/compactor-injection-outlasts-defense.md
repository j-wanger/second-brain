---
name: Injection aimed at the compactor hurt compliance even when the rule was restored
kind: finding
attached_to:
  - {to: agent-writable-state-is-attack-surface, as: evidence+}
---
Under injection attacks aimed at the compactor, the strongest prompt defense restored the rule in 99% of summaries, but compliance stayed worse than with no attack.

## Sources
- notes/items/arxiv-org-abs-2611-03223.md: ARCBench attack and defense factors; 17 cases, k=3

## History
- 2026-11-16 b59: created from ARCBench
