---
name: Whether a coding agent writes its own tests is a model trait, not a success factor
kind: finding
attached_to:
  - {to: independent-verifier, as: evidence+}
---
On SWE-bench Verified, one model wrote tests in 0.6% of tasks and still scored 71.8%, while others wrote them in 83% to 98.6%; resolved and unresolved tasks wrote tests at similar rates.

## Sources
- notes/items/arxiv-org-abs-2602-07900.md: section 4, mini-SWE-agent; detection by test file names, so rates may be undercounted

## History
- 2026-11-16 b50: created from the agent-written tests study
