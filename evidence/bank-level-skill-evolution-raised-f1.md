---
name: Skills learned by whole-bank evolution raised two coding agents' F1
kind: finding
attached_to:
  - {to: reflect-only-on-fixable-failures, as: evidence+}
---
Learned skills raised bug-revealing test generation F1 from 0.28 to 0.38 (mini-SWE-agent) and 0.08 to 0.31 (OpenHands), and Go false-positive filtering F1 from 0.37 to 0.70; human-written skills scored 0.26.

## Sources
- notes/items/arxiv-org-abs-2608-06153.md: GSE results; 108 Java focal methods, one project held out; 500 Go reports; one run per cell at temperature 0, no intervals

## History
- 2026-11-16 b56: created from GSE
- 2026-11-16 f-b56: moved to reflect-only-on-fixable-failures (verifier b56, logs 8541-8543): GSE learns from diagnosed failures, not successful runs
