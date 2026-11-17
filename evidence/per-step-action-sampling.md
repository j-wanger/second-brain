---
name: Sample several actions per step and pick one by pairwise comparison
kind: technique
attached_to:
  - {to: coverage-then-selection, as: technique}
---
At each step, sample 4 candidate actions, drop unparseable and duplicate ones, sample up to 10 when an edit is proposed, and have a model compare candidates in pairs, answering first or second.

## Sources
- sources/repos/SWE-agent__SWE-agent.md: sweagent/agent/action_sampler.py (unmeasured)

## History
- 2026-11-17 b104: created from the SWE-agent repo study
