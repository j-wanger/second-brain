---
name: A tester sub-agent without the builder's interface contract produced failures
kind: finding
attached_to:
  - {to: checker-sees-intent-not-code, as: evidence+}
---
In one concurrent run, a test-writing sub-agent and an implementer disagreed on a return type, giving nine failures: the tester needs the same interface contract the builder gets.

## Sources
- notes/items/arxiv-org-abs-2610-10263.md: Missing Interface Contract class; one case

## History
- 2026-11-16 b43: created from the dynamic-concurrency study
