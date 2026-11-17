---
name: Prompting agents to write or skip their own tests left outcomes unchanged
kind: finding
attached_to:
  - {to: independent-verifier, as: evidence+}
---
Prompts to write or not write tests flipped testing behaviour on 37-75% of tasks, yet about 83% of tasks kept their outcome; net resolved changes were 0, -5, -13 and -9, none significant.

## Sources
- notes/items/arxiv-org-abs-2602-07900.md: RQ3, exact McNemar tests; throwaway tests on Python SWE-bench, one light scaffold; contamination not addressed

## History
- 2026-11-16 b50: created from the agent-written tests study
