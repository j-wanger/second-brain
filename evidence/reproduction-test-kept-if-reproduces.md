---
name: Keep a generated reproduction test only if it reproduces on the original code
kind: technique
attached_to:
  - {to: checker-sees-intent-not-code, as: technique}
---
Generate reproduction tests from the issue as scripts that print reproduced, resolved or other; keep one only if it prints reproduced on the original code, normalize the survivors and pick the most common.

## Sources
- notes/items/arxiv-org-abs-2407-01489.md: section 3.3, generate_reproduction_tests.py

## History
- 2026-11-16 b49: created from Agentless
