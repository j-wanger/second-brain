---
name: Retry whole attempts until a sampled reviewer score accepts one
kind: technique
attached_to:
  - {to: coverage-then-selection, as: technique}
---
Score each attempt by a model reviewer sampled 5 times, the mean minus a penalty for not submitting. Stop at an accept score, an attempt cap or the budget; keep the best, ties going to fewest calls.

## Sources
- sources/repos/SWE-agent__SWE-agent.md: sweagent/agent/reviewer.py (unmeasured)

## History
- 2026-11-17 b104: created from the SWE-agent repo study
